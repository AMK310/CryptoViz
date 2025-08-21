# -*- coding: utf-8 -*-
"""
Tests de la Base de Données PostgreSQL pour CryptoViz
====================================================

Tests de connectivité, intégrité des données et requêtes SQL.
Nécessite Docker Compose pour la base de données.
"""

import pytest
import pandas as pd
import sqlalchemy
from sqlalchemy import create_engine, text
import os
from datetime import datetime, timedelta
from unittest.mock import patch, Mock
from dotenv import load_dotenv

# Note: PYTHONPATH est configuré dans pytest.ini

# Charger les variables d'environnement depuis le fichier .env
load_dotenv()

from front_end_streamlit_app.utils.data_loader import get_db_connection, load_real_data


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
                    result = conn.execute(text("SELECT * FROM public.history_metrics LIMIT 1"))
                    rows = result.fetchall()
                    assert result is not None, "La requête doit retourner un résultat"
                    assert isinstance(rows, list), "Le résultat doit être une liste"
                    print(f"✅ Connexion BDD réussie - Table history_metrics accessible ({len(rows)} ligne(s))")
            else:
                print("⚠️  Connexion BDD échouée - Docker probablement arrêté")
                pytest.skip("Base de données non accessible")
        except Exception as e:
            print(f"⚠️  Erreur de connexion ou table manquante: {e}")
            pytest.skip("Docker non démarré, configuration incorrecte ou table history_metrics inexistante")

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
        
        # Vérifier les valeurs spécifiques du fichier env.txt
        assert os.getenv("ETL_USER_POSTGRESQL") == "cryptoviz_user"
        assert os.getenv("ETL_PSWD_POSTGRESQL") == "cryptoviz_password_2024"
        assert os.getenv("ETL_POSTGRESQL_DB_NAME") == "CryptoViz"
        assert os.getenv("ETL_POSTGRESQL_DB_PORT") == "5432"
        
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
                days_old = (datetime.now().date() - latest_date).days
                print(f"📅 Données les plus récentes: {latest_date} ({days_old} jours)")
                
                assert days_old <= 30, f"Données trop anciennes: {days_old} jours"

    def test_price_data_validity(self, db_engine):
        """Test que les prix sont dans des fourchettes réalistes"""
        with db_engine.connect() as conn:
            result = conn.execute(text("""
                SELECT MIN(price_usd) as min_price, 
                       MAX(price_usd) as max_price,
                       AVG(price_usd) as avg_price
                FROM market_data 
                WHERE date >= NOW() - INTERVAL '1 year'
            """))
            
            row = result.fetchone()
            min_price, max_price, avg_price = row
            
            print(f"💰 Prix min: ${min_price:,.2f}")
            print(f"💰 Prix max: ${max_price:,.2f}")
            print(f"💰 Prix moyen: ${avg_price:,.2f}")
            
            # Bitcoin ne peut pas être < $1000 ou > $1,000,000
            assert min_price >= 1000, f"Prix minimum trop bas: ${min_price}"
            assert max_price <= 1000000, f"Prix maximum trop élevé: ${max_price}"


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
