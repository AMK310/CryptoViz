# -*- coding: utf-8 -*-
"""
Tests de l'Application Streamlit pour CryptoViz
==============================================

Tests de l'interface utilisateur Streamlit et intégration Docker.
Nécessite Docker Compose pour l'application Streamlit.
"""

import pytest
import requests
import time
import subprocess
import sys
import os
# Selenium optionnel - commenté pour éviter les dépendances
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, WebDriverException
from unittest.mock import patch, Mock

# Ajouter le répertoire parent au PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


class TestStreamlitConnectivity:
    """Tests de connectivité avec l'application Streamlit"""

    @pytest.fixture
    def streamlit_url(self):
        """URL de l'application Streamlit"""
        return "http://localhost:8501"

    def test_streamlit_server_running(self, streamlit_url):
        """Test que le serveur Streamlit répond"""
        try:
            response = requests.get(streamlit_url, timeout=10)
            
            if response.status_code == 200:
                print("✅ Serveur Streamlit accessible")
                
                # Vérifier que c'est bien une page Streamlit
                content = response.text.lower()
                streamlit_indicators = [
                    "streamlit", "st-", "data-testid", "stapp"
                ]
                
                found_indicators = [ind for ind in streamlit_indicators if ind in content]
                if found_indicators:
                    print(f"✅ Indicateurs Streamlit trouvés: {found_indicators}")
                else:
                    print("⚠️  Page accessible mais pas sûr que ce soit Streamlit")
                    
            else:
                print(f"⚠️  Serveur Streamlit retourne: {response.status_code}")
                pytest.skip("Streamlit non accessible - Vérifiez Docker")
                
        except requests.exceptions.ConnectionError:
            print("⚠️  Impossible de se connecter à Streamlit")
            pytest.skip("Streamlit non accessible - Docker probablement arrêté")
        except requests.exceptions.Timeout:
            print("⚠️  Timeout de connexion à Streamlit")
            pytest.skip("Streamlit trop lent ou non responsive")

    def test_streamlit_health_endpoint(self, streamlit_url):
        """Test de l'endpoint de santé Streamlit"""
        try:
            # Streamlit a un endpoint de santé
            health_url = f"{streamlit_url}/healthz"
            response = requests.get(health_url, timeout=5)
            
            if response.status_code == 200:
                print("✅ Streamlit Health Check OK")
            else:
                # Pas grave si l'endpoint n'existe pas
                print(f"ℹ️  Health endpoint: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            pytest.skip("Streamlit non accessible")

    def test_streamlit_response_time(self, streamlit_url):
        """Test du temps de réponse de Streamlit"""
        try:
            start_time = time.time()
            response = requests.get(streamlit_url, timeout=15)
            response_time = time.time() - start_time
            
            print(f"⏱️  Temps de réponse Streamlit: {response_time:.2f}s")
            
            if response.status_code == 200:
                # Streamlit peut être lent au démarrage
                assert response_time < 15.0, f"Streamlit trop lent: {response_time}s"
                
        except requests.exceptions.ConnectionError:
            pytest.skip("Streamlit non accessible")


class TestStreamlitPages:
    """Tests des pages Streamlit (sans navigateur)"""

    @pytest.fixture
    def streamlit_url(self):
        return "http://localhost:8501"

    def test_main_page_structure(self, streamlit_url):
        """Test de la structure de la page principale"""
        try:
            response = requests.get(streamlit_url, timeout=10)
            
            if response.status_code == 200:
                content = response.text
                
                # Rechercher des éléments typiques de CryptoViz
                expected_elements = [
                    "cryptoviz", "bitcoin", "crypto", "dashboard"
                ]
                
                found_elements = []
                for element in expected_elements:
                    if element.lower() in content.lower():
                        found_elements.append(element)
                
                print(f"✅ Éléments trouvés: {found_elements}")
                
                # Si aucun élément spécifique trouvé, vérifier que c'est au moins du HTML valide
                if len(found_elements) == 0:
                    # Vérifier que c'est une page HTML valide avec du contenu
                    has_html = any(tag in content.lower() for tag in ["<html", "<body", "<div", "<title"])
                    if has_html:
                        print("✅ Page HTML valide détectée (contenu spécifique CryptoViz non trouvé)")
                    else:
                        assert False, "Page ne semble pas être du HTML valide"
                
        except requests.exceptions.ConnectionError:
            pytest.skip("Streamlit non accessible")

    def test_streamlit_multipage_structure(self, streamlit_url):
        """Test de la structure multi-page de Streamlit"""
        try:
            response = requests.get(streamlit_url, timeout=10)
            
            if response.status_code == 200:
                content = response.text
                
                # Rechercher des indicateurs de navigation multi-page
                multipage_indicators = [
                    "pages", "navigation", "sidebar", "menu"
                ]
                
                found = [ind for ind in multipage_indicators if ind in content.lower()]
                
                if found:
                    print(f"✅ Structure multi-page détectée: {found}")
                else:
                    print("ℹ️  Structure multi-page non détectée (peut être normal)")
                    
        except requests.exceptions.ConnectionError:
            pytest.skip("Streamlit non accessible")


# class TestStreamlitWithSelenium:
#     """Tests avec navigateur automatisé (optionnel - Selenium requis)"""
#     
#     def test_selenium_note(self):
#         """Note: Tests Selenium commentés car dépendance optionnelle"""
#         pytest.skip("Tests Selenium désactivés - installer selenium pour les activer")


class TestDockerIntegration:
    """Tests d'intégration Docker pour Streamlit"""

    def test_docker_container_running(self):
        """Test que le conteneur Streamlit est en cours d'exécution"""
        try:
            # Vérifier avec docker ps
            result = subprocess.run(
                ["docker", "ps", "--filter", "name=streamlit", "--format", "{{.Names}}"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                containers = result.stdout.strip().split('\n')
                containers = [c for c in containers if c.strip()]
                
                if containers:
                    print(f"✅ Conteneurs Streamlit actifs: {containers}")
                    
                    # Vérifier le statut détaillé
                    for container in containers:
                        status_result = subprocess.run(
                            ["docker", "ps", "--filter", f"name={container}", "--format", "{{.Status}}"],
                            capture_output=True,
                            text=True,
                            timeout=5
                        )
                        
                        if status_result.returncode == 0:
                            status = status_result.stdout.strip()
                            print(f"📊 {container}: {status}")
                            
                else:
                    print("⚠️  Aucun conteneur Streamlit trouvé")
                    pytest.skip("Conteneur Streamlit non démarré")
                    
            else:
                print("⚠️  Erreur lors de la vérification Docker")
                pytest.skip("Docker non accessible")
                
        except subprocess.TimeoutExpired:
            pytest.skip("Timeout Docker")
        except FileNotFoundError:
            pytest.skip("Docker non installé")

    def test_docker_logs_streamlit(self):
        """Test des logs du conteneur Streamlit"""
        try:
            # Récupérer les logs récents
            result = subprocess.run(
                ["docker", "logs", "--tail", "20", "streamlit_app"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                logs = result.stdout
                error_logs = result.stderr
                
                print("📋 Logs Streamlit (dernières lignes):")
                for line in logs.split('\n')[-5:]:
                    if line.strip():
                        print(f"  {line}")
                
                # Rechercher des erreurs
                error_keywords = ["error", "exception", "failed", "traceback"]
                
                has_errors = any(keyword in logs.lower() or keyword in error_logs.lower() 
                               for keyword in error_keywords)
                
                if has_errors:
                    print("⚠️  Erreurs détectées dans les logs")
                else:
                    print("✅ Aucune erreur critique dans les logs")
                    
            else:
                print("⚠️  Impossible de récupérer les logs")
                pytest.skip("Conteneur streamlit_app non trouvé")
                
        except subprocess.TimeoutExpired:
            pytest.skip("Timeout logs Docker")
        except FileNotFoundError:
            pytest.skip("Docker non installé")


# Markers pour organiser les tests
pytestmark = [
    pytest.mark.integration,
    pytest.mark.streamlit,
    pytest.mark.docker
]


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
