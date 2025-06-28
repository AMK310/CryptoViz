import streamlit as st
import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv
import logging
import traceback

# Configuration du logger pour Streamlit
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Charger les variables d'environnement
load_dotenv()

# -----------------------
# Configuration de la base de données PostgreSQL
# -----------------------
DB_USER = os.getenv("ETL_USER_POSTGRESQL")
DB_PASSWORD = os.getenv("ETL_PSWD_POSTGRESQL")
DB_HOST = os.getenv("ETL_POSTGRESQL_DB_HOST")
DB_PORT = os.getenv("ETL_POSTGRESQL_DB_PORT")
DB_NAME = os.getenv("ETL_POSTGRESQL_DB_NAME")

logger.info(f"DB_USER: {DB_USER}")
logger.info(f"DB_PASSWORD (hidden): {'*' * len(DB_PASSWORD) if DB_PASSWORD else 'None'}")
logger.info(f"DB_HOST: {DB_HOST}")
logger.info(f"DB_PORT: {DB_PORT}")
logger.info(f"DB_NAME: {DB_NAME}")

# Connexion PostgreSQL
@st.cache_resource
def get_db_connection():
    try:
        if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
            missing_vars = [name for name, val in {
                "DB_USER": DB_USER,
                "DB_PASSWORD": DB_PASSWORD,
                "DB_HOST": DB_HOST,
                "DB_PORT": DB_PORT,
                "DB_NAME": DB_NAME
            }.items() if not val]
            error_msg = f"Variables d'environnement manquantes pour la base de données : {', '.join(missing_vars)}. Veuillez vérifier votre fichier .env ou votre configuration Docker Compose."
            st.error(error_msg)
            logger.error(error_msg)
            return None

        connection_string = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
        logger.info(f"Tentative de connexion à PostgreSQL avec la chaîne : {connection_string}")

        engine = create_engine(connection_string)

        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info("Connexion à la base de données PostgreSQL réussie.")
        return engine
    except Exception as e:
        st.error(f"Erreur de connexion à la base de données : {e}")
        logger.error(f"Erreur détaillée de connexion à la base de données : {e}\n{traceback.format_exc()}")
        return None

engine = get_db_connection()

# -----------------------
# Chargement des données depuis la base
# -----------------------
@st.cache_data(ttl=600)
def load_real_data(_engine):
    if _engine is None:
        st.error("❌ La connexion à la base de données a échoué. Impossible de charger les données.")
        return pd.DataFrame()

    try:
        query = """
        SELECT
            hm.date,
            md.price_usd,
            md.market_cap,
            hm.active_addresses,
            hm.fear_greed_index,
            hm.fear_greed_classification,
            hm.mvrv_z_score
        FROM
            history_metrics hm
        JOIN
            market_data md ON hm.date = md.date
        ORDER BY
            hm.date ASC;
        """
        logger.info(f"Tentative d'exécution de la requête SQL : {query}")

        df = pd.read_sql(query, _engine)
        df['date'] = pd.to_datetime(df['date'])
        logger.info("Chargement des données depuis PostgreSQL réussi.")

        # --- NOUVELLE LOGIQUE DE CONVERSION DE TYPE ---
        # Convertir 'mvrv_z_score' et 'fear_greed_index' en numérique, gérant les erreurs
        for col in ['mvrv_z_score', 'fear_greed_index']:
            # Utiliser pd.to_numeric avec errors='coerce' pour transformer les non-numériques en NaN
            # Puis fillna(0) pour gérer les NaN résultants (ou une autre valeur par défaut)
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        # --- FIN DE LA NOUVELLE LOGIQUE ---


        # Simulations si non disponibles (logique existante)
        if 'RSI14' not in df.columns:
            df['RSI14'] = np.random.uniform(20, 80, len(df))
        if 'MM200' not in df.columns and len(df) >= 200:
            df['MM200'] = df['price_usd'].rolling(window=200).mean().fillna(method='bfill')
        elif 'MM200' not in df.columns:
            df['MM200'] = df['price_usd']
        if 'CPI (%)' not in df.columns:
            df['CPI (%)'] = np.random.uniform(2.5, 3.5, len(df))
        if 'M2 (B$)' not in df.columns:
            df['M2 (B$)'] = np.linspace(21000, 22000, len(df))
        if 'CME Gap Present' not in df.columns:
            df['CME Gap Present'] = np.random.choice([True, False], len(df))

        return df

    except Exception as e:
        st.error(f"Erreur lors du chargement des données depuis PostgreSQL : {e}")
        logger.error(f"Erreur détaillée lors du chargement des données : {e}\n{traceback.format_exc()}")
        return pd.DataFrame()

# -----------------------
# Chargement des données
# -----------------------
data = load_real_data(engine)

if data.empty:
    st.error("❌ Impossible de charger les données depuis la base PostgreSQL.")
    st.stop()

# Renommer les colonnes pour l’interface utilisateur
data = data.rename(columns={
    'date': 'Date',
    'price_usd': 'BTC/USD',
    'active_addresses': 'Adresses actives (k)',
    'mvrv_z_score': 'Z-Score MVRV',
    'fear_greed_index': 'Fear & Greed Index'
})

# Vérification des colonnes essentielles
required_cols = ['Date', 'BTC/USD', 'RSI14', 'MM200', 'Adresses actives (k)',
                 'Z-Score MVRV', 'CPI (%)', 'M2 (B$)', 'Fear & Greed Index', 'CME Gap Present']
for col in required_cols:
    if col not in data.columns:
        st.error(f"La colonne '{col}' est manquante dans les données. Veuillez vérifier les assets Dagster et la base de données.")
        logger.error(f"La colonne '{col}' est manquante dans les données. Vérifiez les assets Dagster et la base de données.")
        st.stop()

# -----------------------
# UI
# -----------------------
st.title("CryptoBot - Tableau de bord décisionnel")

# Résumé synthétique
st.header("📈 Résumé de la tendance actuelle")
latest = data.iloc[-1]
st.metric("Cours BTC/USD", f"{latest['BTC/USD']:.0f} $")
st.metric("RSI14", f"{latest['RSI14']:.0f}")
st.metric("MVRV Z-Score", f"{latest['Z-Score MVRV']:.2f}") # Cette ligne devrait maintenant fonctionner
st.metric("Fear & Greed", f"{latest['Fear & Greed Index']} / 100") # Cette ligne devrait aussi fonctionner

# Logique d'analyse simple
if latest['RSI14'] < 30 and latest['Z-Score MVRV'] < 1:
    st.success("✅ Bon moment pour acheter (RSI bas + MVRV favorable)")
elif latest['RSI14'] > 70:
    st.warning("⚠️ RSI élevé, attention au surachat")
else:
    st.info("⏳ Attendre une meilleure opportunité")

# Indicateurs techniques
st.header("📊 Indicateurs techniques et On-chain")
with st.expander("📉 Voir l'évolution sur 60 jours"):
    st.line_chart(data.set_index('Date')[['BTC/USD', 'MM200']])
    st.line_chart(data.set_index('Date')[['RSI14', 'Z-Score MVRV']])

# Macro & sentiment
st.header("🌍 Macroéconomie & Sentiment")
col1, col2 = st.columns(2)
with col1:
    st.bar_chart(data.set_index('Date')[['CPI (%)']])
    st.bar_chart(data.set_index('Date')[['M2 (B$)']])
with col2:
    st.area_chart(data.set_index('Date')[['Fear & Greed Index']])
    st.bar_chart(data['CME Gap Present'].astype(int))