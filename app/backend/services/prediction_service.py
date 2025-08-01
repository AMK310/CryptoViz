"""
Service de prédiction utilisant le modèle LSTM pour prédire le prix Bitcoin à M+30
"""
import os
import numpy as np
import pandas as pd
from typing import Dict, Any, Optional
import logging

# Configuration pour éviter les erreurs d'importation si TensorFlow n'est pas installé
try:
    import tensorflow as tf
    from tensorflow.keras.models import load_model
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False
    logging.warning("TensorFlow non disponible. Le service de prédiction ne fonctionnera pas.")

logger = logging.getLogger(__name__)

class BitcoinPredictionService:
    """Service de prédiction Bitcoin utilisant un modèle LSTM"""
    
    def __init__(self, model_path: str = "app/models/model.h5"):
        self.model_path = model_path
        self.model = None
        self.is_loaded = False
        
    def load_model(self) -> bool:
        """Charge le modèle LSTM depuis le fichier .h5"""
        try:
            if not TENSORFLOW_AVAILABLE:
                logger.error("TensorFlow n'est pas disponible")
                return False
                
            if not os.path.exists(self.model_path):
                logger.error(f"Modèle non trouvé : {self.model_path}")
                return False
                
            self.model = load_model(self.model_path)
            self.is_loaded = True
            logger.info(f"Modèle chargé avec succès : {self.model_path}")
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors du chargement du modèle : {str(e)}")
            return False
    
    def prepare_features(self, data: pd.DataFrame) -> Optional[np.ndarray]:
        """
        Prépare les features pour la prédiction à partir des données historiques
        
        Args:
            data: DataFrame avec les données Bitcoin (colonnes attendues : price, volume, etc.)
            
        Returns:
            Array NumPy prêt pour la prédiction ou None si erreur
        """
        try:
            # Cette fonction doit être adaptée selon la structure exacte de votre modèle
            # Ici, un exemple générique qui doit être personnalisé
            
            # Assumer que le modèle a besoin des N derniers jours de prix
            sequence_length = 60  # À ajuster selon votre modèle
            
            if len(data) < sequence_length:
                logger.error(f"Pas assez de données : {len(data)} < {sequence_length}")
                return None
            
            # Utiliser les colonnes principales pour la prédiction
            feature_columns = ['price', 'volume']  # À adapter selon vos features
            
            # Vérifier que les colonnes existent
            available_columns = [col for col in feature_columns if col in data.columns]
            if not available_columns:
                logger.error(f"Aucune colonne de features trouvée dans : {list(data.columns)}")
                return None
            
            # Prendre les dernières valeurs
            recent_data = data[available_columns].tail(sequence_length).values
            
            # Normalisation (à adapter selon votre preprocessing)
            # Ici, normalisation min-max simple - à remplacer par votre scaler
            normalized_data = (recent_data - recent_data.min(axis=0)) / (recent_data.max(axis=0) - recent_data.min(axis=0))
            
            # Reshape pour LSTM : (1, sequence_length, n_features)
            features = normalized_data.reshape(1, sequence_length, len(available_columns))
            
            return features
            
        except Exception as e:
            logger.error(f"Erreur lors de la préparation des features : {str(e)}")
            return None
    
    def predict_price(self, data: pd.DataFrame) -> Optional[Dict[str, Any]]:
        """
        Effectue une prédiction du prix Bitcoin à M+30
        
        Args:
            data: DataFrame avec les données historiques
            
        Returns:
            Dictionnaire avec la prédiction et métadonnées ou None si erreur
        """
        try:
            if not self.is_loaded:
                if not self.load_model():
                    return None
            
            # Préparer les features
            features = self.prepare_features(data)
            if features is None:
                return None
            
            # Effectuer la prédiction
            prediction = self.model.predict(features, verbose=0)
            
            # Post-traitement de la prédiction
            # (dénormalisation, conversion en prix réel, etc.)
            predicted_price = float(prediction[0][0])  # À adapter selon votre modèle
            
            # Prix actuel pour calculer la variation
            current_price = float(data['price'].iloc[-1]) if 'price' in data.columns else None
            
            # Calculer la variation prédite
            price_change = None
            price_change_percent = None
            if current_price:
                price_change = predicted_price - current_price
                price_change_percent = (price_change / current_price) * 100
            
            # Générer une recommandation DCA simple
            dca_recommendation = self._generate_dca_recommendation(price_change_percent)
            
            result = {
                "predicted_price": predicted_price,
                "current_price": current_price,
                "price_change": price_change,
                "price_change_percent": price_change_percent,
                "prediction_horizon": "30 jours",
                "dca_recommendation": dca_recommendation,
                "confidence": "moyenne",  # À calculer selon votre modèle
                "timestamp": pd.Timestamp.now().isoformat()
            }
            
            logger.info(f"Prédiction générée : {predicted_price}")
            return result
            
        except Exception as e:
            logger.error(f"Erreur lors de la prédiction : {str(e)}")
            return None
    
    def _generate_dca_recommendation(self, price_change_percent: Optional[float]) -> str:
        """Génère une recommandation DCA basée sur la prédiction"""
        if price_change_percent is None:
            return "Continuer DCA habituel (prédiction incertaine)"
        
        if price_change_percent < -10:
            return "Augmenter DCA (+30%) - Forte baisse prédite"
        elif price_change_percent < -5:
            return "Augmenter légèrement DCA (+15%) - Baisse modérée prédite"
        elif price_change_percent > 15:
            return "Réduire DCA (-20%) - Forte hausse prédite"
        elif price_change_percent > 7:
            return "Réduire légèrement DCA (-10%) - Hausse modérée prédite"
        else:
            return "Maintenir DCA habituel - Prix stable prédit"

# Instance globale du service
prediction_service = BitcoinPredictionService()