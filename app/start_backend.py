#!/usr/bin/env python3
"""
Script pour démarrer le backend Flask de prédictions
Peut être utilisé en standalone ou intégré dans Docker
"""
import os
import sys
import logging
from threading import Thread
import time

# Ajouter le répertoire app au path pour les imports
sys.path.insert(0, os.path.dirname(__file__))

def start_flask_server():
    """Démarre le serveur Flask"""
    try:
        from backend.api import app
        
        # Configuration depuis les variables d'environnement
        port = int(os.environ.get('FLASK_PORT', 5000))
        debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
        host = os.environ.get('FLASK_HOST', '0.0.0.0')
        
        logging.info(f"Démarrage du backend Flask sur {host}:{port}")
        
        # Démarrer Flask
        app.run(host=host, port=port, debug=debug, use_reloader=False)
        
    except Exception as e:
        logging.error(f"Erreur lors du démarrage du backend Flask : {str(e)}")
        sys.exit(1)

def check_backend_health(max_retries=10, delay=2):
    """Vérifie que le backend est accessible"""
    import requests
    
    port = int(os.environ.get('FLASK_PORT', 5000))
    url = f"http://localhost:{port}/health"
    
    for i in range(max_retries):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                logging.info("✅ Backend Flask opérationnel")
                return True
        except:
            pass
        
        logging.info(f"Attente du backend Flask... ({i+1}/{max_retries})")
        time.sleep(delay)
    
    logging.error("❌ Backend Flask non accessible")
    return False

if __name__ == "__main__":
    # Configuration du logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Démarrer le serveur Flask
    start_flask_server()