"""
Data loader pour le backend ML - Version sans Streamlit
"""
import pandas as pd
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv
import logging

# Charger les variables d'environnement
load_dotenv()

logger = logging.getLogger(__name__)

# Configuration base de données
DB_USER = os.getenv("ETL_USER_POSTGRESQL")
DB_PASSWORD = os.getenv("ETL_PSWD_POSTGRESQL")
DB_HOST = os.getenv("ETL_POSTGRESQL_DB_HOST")
DB_PORT = 5432
DB_NAME = os.getenv("ETL_POSTGRESQL_DB_NAME")

def get_db_connection():
    """Connexion à la base de données PostgreSQL"""
    try:
        if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
            logger.error("Variables d'environnement manquantes pour la base de données.")
            return None
        
        connection_string = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
        engine = create_engine(connection_string)
        
        # Test de connexion
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        
        logger.info("Connexion à la base de données réussie")
        return engine
        
    except Exception as e:
        logger.error(f"Erreur de connexion à la base de données : {e}")
        return None

def load_real_data(engine):
    """Charge les données depuis PostgreSQL"""
    if engine is None:
        logger.error("La connexion à la base de données a échoué.")
        return pd.DataFrame()
    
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
        df = pd.read_sql(query, engine)
        df['date'] = pd.to_datetime(df['date'])
        
        if df.empty:
            logger.warning("Aucune donnée trouvée dans la base PostgreSQL.")
        else:
            logger.info(f"Chargé {len(df)} lignes de données depuis PostgreSQL")
        
        return df
        
    except Exception as e:
        logger.error(f"Erreur lors du chargement des données depuis PostgreSQL : {e}")
        return pd.DataFrame()

def rename_columns(df):
    """Renomme les colonnes pour être cohérent avec l'interface"""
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
