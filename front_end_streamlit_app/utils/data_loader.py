import pandas as pd
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

DB_USER = os.getenv("ETL_USER_POSTGRESQL")
DB_PASSWORD = os.getenv("ETL_PSWD_POSTGRESQL")
DB_HOST = os.getenv("ETL_POSTGRESQL_DB_HOST")
DB_PORT = 5432
DB_NAME = os.getenv("ETL_POSTGRESQL_DB_NAME")

@st.cache_resource
def get_db_connection():
    try:
        if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
            st.error("Variables d'environnement manquantes pour la base de données.")
            return None
        connection_string = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
        engine = create_engine(connection_string)
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return engine
    except Exception as e:
        print(f"Erreur de connexion à la base de données : {e}")
        st.error(f"Erreur de connexion à la base de données : {e}")
        return None

@st.cache_data(ttl=600)
def load_real_data(_engine):
    if _engine is None:
        st.error("❌ La connexion à la base de données a échoué. Impossible de charger les données.")
        st.stop()
    try:
        query = """
        SELECT
            hm.*,
            md.price_usd,
            md.market_cap
        FROM
            history_metrics hm
        JOIN
            market_data md ON hm.date = md.date
        ORDER BY
            hm.date ASC;
        """
        df = pd.read_sql(query, _engine)
        df['date'] = pd.to_datetime(df['date'])
        if df.empty:
            st.error("❌ Impossible de charger les données depuis la base PostgreSQL.")
            st.stop()
        return df
    except Exception as e:
        st.error(f"Erreur lors du chargement des données depuis PostgreSQL : {e}")
        st.stop()

def rename_columns(df):
    rename_dict = {
        'date': 'Date',
        'price_usd': 'Prix BTC ($)',
        'mvrv_z_score': 'Z-Score MVRV',
        'fear_greed_index': 'Fear & Greed Index',
        'active_addresses': 'Adresses actives (k)',
        'market_cap': 'Capitalisation boursière',
        'fear_greed_classification': 'Fear & Greed Class',
        # Nouvelles colonnes pour les indicateurs techniques
        'mm200': 'MM200',
        'rsi14': 'RSI14',
        'volume': 'Volume',
        # Nouvelles colonnes on-chain
        'onchain_volume': 'Onchain Volume',
        'hashrate': 'Hashrate',
        'transaction_count': 'Nombre de transactions',
        'cme_gap_present': 'CME Gap Present',
        # Sentiment
        'social_index': 'Social Index',
    }
    return df.rename(columns=rename_dict)

def filter_by_date(data, date_col='Date'):
    import datetime
    min_date = data[date_col].min()
    max_date = data[date_col].max()
    key_range = f"date_range_{date_col}"
    # Initialisation de la plage de dates dans session_state si besoin
    if key_range not in st.session_state:
        st.session_state[key_range] = (min_date, max_date)

    # Bouton de réinitialisation
    if st.button("Réinitialiser la plage de dates"):
        st.session_state[key_range] = (min_date, max_date)

    date_range = st.date_input(
        "Sélectionnez la plage de dates :",
        value=st.session_state[key_range],
        min_value=min_date,
        max_value=max_date,
        key=key_range,
        format="DD/MM/YYYY"
    )
    
    # Mettre à jour la session_state si l'utilisateur change la date
    if date_range != st.session_state[key_range]:
        st.session_state[key_range] = date_range

    # Affichage de la plage sélectionnée au format français
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        st.info(f"Période sélectionnée : {start_date.strftime('%d/%m/%Y')} au {end_date.strftime('%d/%m/%Y')}")
        data_filtered = data[(data[date_col] >= pd.to_datetime(start_date)) & (data[date_col] <= pd.to_datetime(end_date))]
    else:
        data_filtered = data
    if data_filtered.empty:
        st.warning("Aucune donnée pour la période sélectionnée.")
        st.stop()
    return data_filtered

#def get_last_update(engine):
    #query = "SELECT last_update FROM update_log ORDER BY last_update DESC LIMIT 1;"
    #df = pd.read_sql(query, engine)
    #if not df.empty:
    #    return df.iloc[0, 0]
    #else:
    #    return None