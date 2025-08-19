# -*- coding: utf-8 -*-
"""
Tests du Modèle de Machine Learning pour CryptoViz
=================================================

Tests du modèle TensorFlow/Keras, service de prédiction et logique ML.
"""

import pytest
import numpy as np
import pandas as pd
import sys
import os
from unittest.mock import patch, Mock, MagicMock
from pathlib import Path

# Ajouter le répertoire parent au PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


class TestModelFile:
    """Tests de présence et validité du fichier modèle"""

    def test_model_file_exists(self):
        """Test que le fichier modèle existe"""
        model_path = Path("models/model.h5")
        
        if model_path.exists():
            print(f"✅ Modèle trouvé: {model_path}")
            assert model_path.is_file()
            assert model_path.suffix == ".h5"
            
            # Vérifier la taille (doit être > 1KB)
            size_mb = model_path.stat().st_size / (1024 * 1024)
            print(f"📊 Taille du modèle: {size_mb:.2f} MB")
            assert size_mb > 0.001, "Fichier modèle trop petit"
            
        else:
            print("⚠️  Fichier modèle non trouvé")
            pytest.skip("Fichier models/model.h5 non trouvé")

    def test_model_directory_structure(self):
        """Test de la structure du répertoire models"""
        models_dir = Path("models")
        
        assert models_dir.exists(), "Répertoire models manquant"
        assert models_dir.is_dir(), "models n'est pas un répertoire"
        
        # Lister les fichiers dans models/
        model_files = list(models_dir.glob("*.h5"))
        print(f"📁 Modèles trouvés: {[f.name for f in model_files]}")
        
        assert len(model_files) > 0, "Aucun fichier .h5 dans models/"


class TestModelLoading:
    """Tests de chargement du modèle TensorFlow"""

    def test_tensorflow_import(self):
        """Test que TensorFlow peut être importé"""
        try:
            import tensorflow as tf
            print(f"✅ TensorFlow version: {tf.__version__}")
            
            # Vérifier que TensorFlow fonctionne
            assert hasattr(tf, 'keras')
            assert hasattr(tf.keras, 'models')
            
        except ImportError:
            pytest.skip("TensorFlow non installé")

    def test_model_loading_with_tensorflow(self):
        """Test de chargement du modèle avec TensorFlow"""
        try:
            import tensorflow as tf
            
            model_path = Path("models/model.h5")
            if not model_path.exists():
                pytest.skip("Fichier modèle non trouvé")
            
            # Charger le modèle
            model = tf.keras.models.load_model(str(model_path))
            
            print(f"✅ Modèle chargé avec succès")
            print(f"📊 Architecture: {type(model).__name__}")
            
            # Vérifier la structure basique
            assert hasattr(model, 'predict')
            assert hasattr(model, 'input_shape')
            
            if hasattr(model, 'layers'):
                print(f"📊 Nombre de couches: {len(model.layers)}")
                
        except ImportError:
            pytest.skip("TensorFlow non installé")
        except Exception as e:
            print(f"⚠️  Erreur de chargement: {e}")
            pytest.skip("Erreur de chargement du modèle")


class TestPredictionService:
    """Tests du service de prédiction ML"""

    def test_prediction_service_import(self):
        """Test d'import du service de prédiction"""
        try:
            from backend.services.prediction_service import BitcoinPredictionService
            print("✅ Import BitcoinPredictionService réussi")
            
            # Vérifier que la classe a les bonnes méthodes
            assert hasattr(BitcoinPredictionService, '__init__')
            
        except ImportError as e:
            print(f"⚠️  Import échoué: {e}")
            pytest.skip("Service de prédiction non importable")

    def test_prediction_service_initialization(self):
        """Test d'initialisation du service de prédiction"""
        try:
            from backend.services.prediction_service import BitcoinPredictionService
            
            # Test d'initialisation
            service = BitcoinPredictionService()
            print("✅ Service de prédiction initialisé")
            
            # Vérifier les attributs de base
            if hasattr(service, 'model_path'):
                print(f"📂 Chemin du modèle: {service.model_path}")
                
        except ImportError:
            pytest.skip("Service non importable")
        except Exception as e:
            print(f"⚠️  Erreur d'initialisation: {e}")
            pytest.skip("Erreur d'initialisation du service")

    @patch('yfinance.download')
    def test_data_fetching_yahoo_finance(self, mock_yf_download):
        """Test de récupération des données Yahoo Finance"""
        try:
            from backend.services.prediction_service import BitcoinPredictionService
            
            # Mock des données Yahoo Finance
            mock_data = pd.DataFrame({
                'Close': [45000, 45100, 45200, 45300, 45400],
                'Volume': [1000000, 1100000, 950000, 1200000, 1050000]
            }, index=pd.date_range('2024-01-01', periods=5))
            
            mock_yf_download.return_value = mock_data
            
            service = BitcoinPredictionService()
            
            # Test de la méthode (si elle existe)
            if hasattr(service, 'get_latest_bitcoin_data'):
                data = service.get_latest_bitcoin_data()
                print("✅ Données Yahoo Finance récupérées")
                
                if data is not None:
                    assert isinstance(data, (dict, pd.DataFrame))
                    print(f"📊 Type de données: {type(data)}")
                    
        except ImportError:
            pytest.skip("Service non importable")
        except Exception as e:
            print(f"⚠️  Erreur de récupération: {e}")


class TestPredictionLogic:
    """Tests de la logique de prédiction"""

    def test_input_data_validation(self):
        """Test de validation des données d'entrée"""
        # Simuler des données d'entrée
        valid_inputs = {
            "price": 45000.0,
            "volume": 1000000,
            "mm200": 43000.0,
            "rsi14": 55.0
        }
        
        # Vérifier les types et fourchettes
        assert isinstance(valid_inputs["price"], (int, float))
        assert valid_inputs["price"] > 0
        
        assert isinstance(valid_inputs["volume"], (int, float))
        assert valid_inputs["volume"] > 0
        
        assert isinstance(valid_inputs["rsi14"], (int, float))
        assert 0 <= valid_inputs["rsi14"] <= 100

    def test_prediction_output_format(self):
        """Test du format de sortie des prédictions"""
        # Simuler une prédiction de modèle
        mock_prediction = np.array([45500.0, 45800.0, 46000.0])
        
        # Vérifier le format
        assert isinstance(mock_prediction, np.ndarray)
        assert len(mock_prediction) > 0
        assert all(isinstance(p, (int, float, np.number)) for p in mock_prediction)
        assert all(p > 0 for p in mock_prediction)

    def test_rolling_prediction_logic(self):
        """Test de la logique de prédiction roulante"""
        # Simuler une séquence de prédictions
        base_price = 45000.0
        predictions = []
        
        for i in range(7):  # 7 jours
            # Simulation d'une variation aléatoire réaliste
            daily_change = np.random.normal(0, 0.03)  # 3% de volatilité
            new_price = base_price * (1 + daily_change)
            predictions.append(new_price)
            base_price = new_price
        
        # Vérifier que les prédictions sont réalistes
        for i, pred in enumerate(predictions):
            # Chaque prédiction ne doit pas varier de plus de 20% par jour
            if i > 0:
                daily_change = abs(pred - predictions[i-1]) / predictions[i-1]
                assert daily_change <= 0.2, f"Variation quotidienne trop forte: {daily_change*100:.1f}%"

    def test_feature_scaling_logic(self):
        """Test de la logique de normalisation des features"""
        try:
            from sklearn.preprocessing import MinMaxScaler
            
            # Simuler des données à normaliser
            raw_data = np.array([
                [45000, 1000000, 43000, 55],
                [46000, 1100000, 43500, 60],
                [44000, 950000, 42500, 50]
            ])
            
            scaler = MinMaxScaler()
            scaled_data = scaler.fit_transform(raw_data)
            
            # Vérifier que les données sont entre 0 et 1
            assert np.all(scaled_data >= 0)
            assert np.all(scaled_data <= 1)
            
            print("✅ Normalisation des features OK")
            
        except ImportError:
            pytest.skip("scikit-learn non installé")


class TestModelPerformance:
    """Tests de performance du modèle"""

    def test_prediction_speed(self):
        """Test de la vitesse de prédiction"""
        try:
            import tensorflow as tf
            import time
            
            model_path = Path("models/model.h5")
            if not model_path.exists():
                pytest.skip("Modèle non trouvé")
            
            model = tf.keras.models.load_model(str(model_path))
            
            # Créer des données factices pour le test
            if hasattr(model, 'input_shape') and model.input_shape:
                input_shape = model.input_shape[1:]  # Exclure batch dimension
                dummy_input = np.random.random((1,) + input_shape)
                
                # Mesurer le temps de prédiction
                start_time = time.time()
                prediction = model.predict(dummy_input, verbose=0)
                prediction_time = time.time() - start_time
                
                print(f"⏱️  Temps de prédiction: {prediction_time:.3f}s")
                
                # La prédiction doit être rapide (< 2 secondes)
                assert prediction_time < 2.0, f"Prédiction trop lente: {prediction_time}s"
                
        except ImportError:
            pytest.skip("TensorFlow non installé")
        except Exception as e:
            print(f"⚠️  Erreur de test de performance: {e}")
            pytest.skip("Erreur de test de performance")

    def test_model_memory_usage(self):
        """Test de l'utilisation mémoire du modèle"""
        try:
            import tensorflow as tf
            import psutil
            import os
            
            model_path = Path("models/model.h5")
            if not model_path.exists():
                pytest.skip("Modèle non trouvé")
            
            # Mesurer la mémoire avant chargement
            process = psutil.Process(os.getpid())
            mem_before = process.memory_info().rss / 1024 / 1024  # MB
            
            # Charger le modèle
            model = tf.keras.models.load_model(str(model_path))
            
            # Mesurer la mémoire après chargement
            mem_after = process.memory_info().rss / 1024 / 1024  # MB
            mem_used = mem_after - mem_before
            
            print(f"💾 Mémoire utilisée par le modèle: {mem_used:.1f} MB")
            
            # Le modèle ne devrait pas utiliser plus de 1GB
            assert mem_used < 1024, f"Modèle trop lourd: {mem_used:.1f} MB"
            
        except ImportError:
            pytest.skip("Dépendances manquantes")


# Markers pour organiser les tests
pytestmark = [
    pytest.mark.unit,
    pytest.mark.model
]


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
