"""
API Flask pour les prédictions Bitcoin
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
import sys
import os

# Ajouter le répertoire parent pour les imports
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from backend.services.prediction_service import prediction_service
from utils.data_loader import get_db_connection, load_real_data, rename_columns

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Créer l'application Flask
app = Flask(__name__)
CORS(app)  # Permettre les requêtes cross-origin depuis Streamlit

@app.route('/health', methods=['GET'])
def health_check():
    """Point de terminaison de vérification de santé"""
    return jsonify({"status": "healthy", "service": "bitcoin-prediction-api"}), 200

@app.route('/predict', methods=['POST'])
def predict_bitcoin_price():
    """
    Endpoint principal pour prédire le prix Bitcoin à M+30
    
    Expected payload (optionnel):
    {
        "use_latest_data": true,  // Utilise les dernières données de la DB
        "data": [...],            // Ou données personnalisées (format à définir)
    }
    """
    try:
        # Par défaut, utiliser les dernières données de la base
        request_data = request.get_json() if request.is_json else {}
        use_latest_data = request_data.get('use_latest_data', True)
        
        if use_latest_data:
            # Charger les données depuis la base de données
            logger.info("Chargement des données depuis la base de données")
            engine = get_db_connection()
            data = load_real_data(engine)
            data = rename_columns(data)
            
            if data.empty:
                return jsonify({
                    "error": "Aucune donnée disponible dans la base de données",
                    "success": False
                }), 400
        else:
            # Utiliser des données personnalisées (à implémenter si nécessaire)
            return jsonify({
                "error": "Données personnalisées non implémentées",
                "success": False
            }), 400
        
        # Effectuer la prédiction
        logger.info("Démarrage de la prédiction")
        prediction_result = prediction_service.predict_price(data)
        
        if prediction_result is None:
            return jsonify({
                "error": "Échec de la prédiction. Vérifiez les logs pour plus de détails.",
                "success": False
            }), 500
        
        # Ajouter des métadonnées sur la requête
        prediction_result["success"] = True
        prediction_result["data_points_used"] = len(data)
        prediction_result["model_loaded"] = prediction_service.is_loaded
        
        logger.info(f"Prédiction réussie : {prediction_result['predicted_price']}")
        return jsonify(prediction_result), 200
        
    except Exception as e:
        logger.error(f"Erreur dans l'endpoint de prédiction : {str(e)}")
        return jsonify({
            "error": f"Erreur interne du serveur : {str(e)}",
            "success": False
        }), 500

@app.route('/model/status', methods=['GET'])
def model_status():
    """Vérifier le statut du modèle ML"""
    try:
        status = {
            "model_loaded": prediction_service.is_loaded,
            "model_path": prediction_service.model_path,
            "model_exists": os.path.exists(prediction_service.model_path),
            "tensorflow_available": True
        }
        
        try:
            import tensorflow as tf
            status["tensorflow_version"] = tf.__version__
        except ImportError:
            status["tensorflow_available"] = False
            status["tensorflow_version"] = None
        
        return jsonify(status), 200
        
    except Exception as e:
        logger.error(f"Erreur lors de la vérification du statut : {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route('/model/reload', methods=['POST'])
def reload_model():
    """Recharger le modèle ML"""
    try:
        success = prediction_service.load_model()
        return jsonify({
            "success": success,
            "model_loaded": prediction_service.is_loaded,
            "message": "Modèle rechargé avec succès" if success else "Échec du rechargement"
        }), 200 if success else 500
        
    except Exception as e:
        logger.error(f"Erreur lors du rechargement : {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint non trouvé"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Erreur interne du serveur"}), 500

if __name__ == '__main__':
    # Démarrer le serveur Flask
    port = int(os.environ.get('FLASK_PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Démarrage de l'API de prédiction sur le port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)