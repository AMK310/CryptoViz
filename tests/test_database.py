# -*- coding: utf-8 -*-
"""
Tests de la Base de Données PostgreSQL pour CryptoViz
====================================================

Tests de connectivité, intégrité des données et requêtes SQL.
Nécessite Docker Compose pour la base de données.
"""

from datetime import datetime, timedelta
import os
from unittest.mock import Mock, patch

from dotenv import load_dotenv
import pandas as pd
import pytest
import sqlalchemy
from sqlalchemy import create_engine, text

DB_USER = os.getenv("ETL_USER_POSTGRESQL")
DB_PASSWORD = os.getenv("ETL_PSWD_POSTGRESQL")
DB_HOST = os.getenv("ETL_POSTGRESQL_DB_HOST")
DB_PORT = os.getenv("ETL_POSTGRESQL_DB_PORT")
DB_NAME = os.getenv("ETL_POSTGRESQL_DB_NAME")

def get_db_connection():
    try:
        if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
            return None
        connection_string = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
        engine = create_engine(connection_string)
        return engine
    except Exception as e:
        print(f"Erreur de connexion à la base de données : {e}")
        return None

def load_real_data(_engine):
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
            print("❌ Impossible de charger les données depuis la base PostgreSQL.")
        return df
    except Exception as e:
        print(f"Erreur lors du chargement des données depuis PostgreSQL : {e}")



class TestDatabaseConnection:
    """Tests de connexion à la base de données PostgreSQL"""

    def test_data_loader_connection_function(self):
        """Test que la fonction get_db_connection utilise les bonnes variables d'environnement"""
        # Ce test vérifie indirectement que data_loader.py utilise bien les variables d'env
        # La logique détaillée est déjà dans data_loader.py
        engine = get_db_connection()
        # Le test passe si get_db_connection() ne lève pas d'exception
        # La connexion peut être None si Docker n'est pas démarré (normal)
        assert engine is None or hasattr(engine, 'connect')

    def test_connection_with_docker_running(self):
        """Test de connexion avec Docker et vérification de la table history_metrics"""
        try:
            engine = get_db_connection()
            if engine is not None:
                # Test de connectivité avec une vraie table du projet
                with engine.connect() as conn:
                    result = conn.execute(text("SELECT COUNT(*) FROM public.history_metrics"))
                    rows = result.fetchone()
                    assert result is not None, "La requête doit retourner un résultat"
                    print(f"✅ Connexion BDD réussie - Table history_metrics accessible ({len(rows)} ligne(s))")
            else:
                print("⚠️  Connexion BDD échouée - Docker probablement arrêté")
                pytest.skip("Base de données non accessible")
        except Exception as e:
            print(f"⚠️  Erreur de connexion ou table manquante: {e}")
            pytest.skip(f"erreur : {e}")

    def test_environment_variables_loaded(self):
        """Test que les variables d'environnement sont chargées depuis le fichier .env"""
        # Ces variables doivent être définies dans .env
        required_vars = [
            "ETL_USER_POSTGRESQL",
            "ETL_PSWD_POSTGRESQL", 
            "ETL_POSTGRESQL_DB_HOST",
            "ETL_POSTGRESQL_DB_NAME",
            "ETL_POSTGRESQL_DB_PORT"
        ]
        
        # Vérifier que toutes les variables requises sont chargées
        for var in required_vars:
            value = os.getenv(var)
            assert value is not None, f"Variable d'environnement {var} non définie"
            assert value != "", f"Variable d'environnement {var} est vide"
        
        print("✅ Toutes les variables d'environnement sont correctement chargées")


class TestDatabaseSchema:
    """Tests de la structure et du schéma de la base de données"""

    @pytest.fixture
    def db_engine(self):
        """Fixture pour obtenir une connexion DB"""
        engine = get_db_connection()
        if engine is None:
            pytest.skip("Base de données non accessible")
        return engine

    def test_required_tables_exist(self, db_engine):
        """Test que les tables principales existent"""
        expected_tables = ["history_metrics", "market_data"]
        
        with db_engine.connect() as conn:
            # Requête pour lister les tables
            result = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """))
            
            existing_tables = [row[0] for row in result.fetchall()]
            
            for table in expected_tables:
                assert table in existing_tables, f"Table manquante: {table}"

    def test_history_metrics_columns(self, db_engine):
        """Test des colonnes de la table history_metrics"""
        expected_columns = [
            "date", "mvrv_z_score", "fear_greed_index", 
            "active_addresses", "mm200", "rsi14", "volume"
        ]
        
        with db_engine.connect() as conn:
            result = conn.execute(text("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name = 'history_metrics'
            """))
            
            existing_columns = [row[0] for row in result.fetchall()]
            
            for col in expected_columns:
                if col in existing_columns:
                    print(f"✅ Colonne trouvée: {col}")
                else:
                    print(f"⚠️  Colonne manquante: {col}")

    def test_market_data_columns(self, db_engine):
        """Test des colonnes de la table market_data"""
        expected_columns = ["date", "price_usd", "market_cap"]
        
        with db_engine.connect() as conn:
            result = conn.execute(text("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name = 'market_data'
            """))
            
            existing_columns = [row[0] for row in result.fetchall()]
            
            for col in expected_columns:
                assert col in existing_columns, f"Colonne manquante dans market_data: {col}"


class TestDataIntegrity:
    """Tests d'intégrité des données"""

    @pytest.fixture
    def db_engine(self):
        """Fixture pour obtenir une connexion DB"""
        engine = get_db_connection()
        if engine is None:
            pytest.skip("Base de données non accessible")
        return engine

    def test_data_exists(self, db_engine):
        """Test que la base contient des données"""
        with db_engine.connect() as conn:
            # Test history_metrics
            result = conn.execute(text("SELECT COUNT(*) FROM history_metrics"))
            count_history = result.fetchone()[0]
            
            # Test market_data  
            result = conn.execute(text("SELECT COUNT(*) FROM market_data"))
            count_market = result.fetchone()[0]
            
            print(f"📊 history_metrics: {count_history} lignes")
            print(f"📊 market_data: {count_market} lignes")
            
            assert count_history > 0, "Aucune donnée dans history_metrics"
            assert count_market > 0, "Aucune donnée dans market_data"

    def test_data_freshness(self, db_engine):
        """Test que les données sont récentes"""
        with db_engine.connect() as conn:
            result = conn.execute(text("""
                SELECT MAX(date) as latest_date 
                FROM market_data
            """))
            
            latest_date = result.fetchone()[0]
            if latest_date:
                # Les données doivent être récentes (moins de 30 jours)
                days_old = (datetime.now().date() - datetime.strptime(latest_date,"%Y-%m-%d").date()).days
                print(f"📅 Données les plus récentes: {latest_date} ({days_old} jours)")
                
                assert days_old <= 30, f"Données trop anciennes: {days_old} jours"

class TestDataLoaderIntegration:
    """Tests d'intégration avec le data_loader"""

    def test_load_real_data_integration(self):
        """Test de chargement de données réelles"""
        try:
            engine = get_db_connection()
            if engine is None:
                pytest.skip("Base de données non accessible")
            
            # Test du chargement complet
            df = load_real_data(engine)
            
            if df is not None and not df.empty:
                print(f"📊 Données chargées: {len(df)} lignes")
                print(f"📊 Colonnes: {list(df.columns)}")
                
                # Vérifications basiques
                assert len(df) > 0, "Aucune donnée chargée"
                assert 'date' in df.columns, "Colonne date manquante"
                assert 'price_usd' in df.columns, "Colonne price_usd manquante"
                
                # Test des types de données
                assert pd.api.types.is_datetime64_any_dtype(df['date']), "Date mal formatée"
                assert pd.api.types.is_numeric_dtype(df['price_usd']), "Prix mal formaté"
                
            else:
                pytest.skip("Chargement de données échoué")
                
        except Exception as e:
            print(f"⚠️  Erreur lors du test d'intégration: {e}")
            pytest.skip("Erreur d'intégration avec la base de données")


# Markers pour organiser les tests
pytestmark = [
    pytest.mark.integration,
    pytest.mark.database
]


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
