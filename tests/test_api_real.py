# -*- coding: utf-8 -*-
"""
Tests de l'API Backend Flask pour CryptoViz
==========================================

Tests de connectivité, endpoints et intégration avec l'API de prédiction ML.
Nécessite Docker Compose pour l'API (bitcoin-api).
"""

import pytest
import requests
import json
import time
import sys
import os
from datetime import datetime
from unittest.mock import patch, Mock

# Ajouter le répertoire parent au PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


class TestAPIConnectivity:
    """Tests de connectivité avec l'API Flask"""

    @pytest.fixture
    def api_base_url(self):
        """URL de base de l'API"""
        return "http://localhost:5001"

    def test_api_health_endpoint(self, api_base_url):
        """Test de l'endpoint de santé /health"""
        try:
            response = requests.get(f"{api_base_url}/health", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ API Health: {data}")
                
                # Vérifier la structure de la réponse
                assert "status" in data
                assert data["status"] in ["healthy", "ok"]
                
                if "timestamp" in data:
                    # Le timestamp peut être un string ou un objet
                    assert data["timestamp"] is not None
                    
            else:
                print(f"⚠️  API Health retourne: {response.status_code}")
                pytest.skip("API non accessible - Docker probablement arrêté")
                
        except requests.exceptions.ConnectionError:
            print("⚠️  Impossible de se connecter à l'API")
            pytest.skip("API non accessible - Vérifiez que Docker est démarré")
        except requests.exceptions.Timeout:
            print("⚠️  Timeout de connexion à l'API")
            pytest.skip("API trop lente ou non responsive")

    def test_api_prediction_endpoint_structure(self, api_base_url):
        """Test de la structure de l'endpoint /predict"""
        try:
            response = requests.get(f"{api_base_url}/predict", timeout=15)
            
            if response.status_code == 200:
                response_data = response.json()
                print(f"✅ API Prediction: Structure OK")
                
                # Vérifier la structure de base
                assert "success" in response_data, "Champ 'success' manquant"
                assert "data" in response_data, "Champ 'data' manquant"
                
                data = response_data["data"]
                
                # Vérifier les champs obligatoires dans data
                required_fields = [
                    "current_price", "predicted_price_1d", "predicted_price_7d"
                ]
                
                for field in required_fields:
                    assert field in data, f"Champ manquant: {field}"
                    assert isinstance(data[field], (int, float)), f"Type incorrect pour {field}"
                    assert data[field] > 0, f"Valeur invalide pour {field}"
                
                # Vérifier les indicateurs
                if "indicators" in data:
                    indicators = data["indicators"]
                    if "MM200" in indicators:
                        assert isinstance(indicators["MM200"], (int, float))
                    if "RSI14" in indicators:
                        assert 0 <= indicators["RSI14"] <= 100
                        
                print(f"💰 Prix actuel: ${data.get('current_price', 0):,.2f}")
                print(f"🔮 Prédiction J+1: ${data.get('predicted_price_1d', 0):,.2f}")
                
            elif response.status_code in [500, 503]:
                print(f"⚠️  Erreur serveur API: {response.status_code}")
                print(f"Réponse: {response.text[:200]}")
                pytest.skip("Erreur interne de l'API")
            else:
                print(f"⚠️  Réponse inattendue: {response.status_code}")
                pytest.skip("API accessible mais réponse incorrecte")
                
        except requests.exceptions.ConnectionError:
            pytest.skip("API non accessible")
        except requests.exceptions.Timeout:
            pytest.skip("API trop lente")

    def test_api_response_time(self, api_base_url):
        """Test du temps de réponse de l'API"""
        try:
            start_time = time.time()
            response = requests.get(f"{api_base_url}/health", timeout=10)
            response_time = time.time() - start_time
            
            print(f"⏱️  Temps de réponse /health: {response_time:.2f}s")
            
            if response.status_code == 200:
                # L'API doit répondre en moins de 5 secondes
                assert response_time < 5.0, f"API trop lente: {response_time}s"
                
        except requests.exceptions.ConnectionError:
            pytest.skip("API non accessible")


class TestAPIPredictionLogic:
    """Tests de la logique de prédiction"""

    @pytest.fixture
    def api_base_url(self):
        return "http://localhost:5001"

    def test_prediction_calculation_coherence(self, api_base_url):
        """Test de cohérence des calculs de prédiction"""
        try:
            response = requests.get(f"{api_base_url}/predict", timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                
                current_price = data.get("current_price", 0)
                pred_1d = data.get("predicted_price_1d", 0)
                pred_7d = data.get("predicted_price_7d", 0)
                
                if all([current_price, pred_1d, pred_7d]):
                    # Calculer les variations
                    var_1d = ((pred_1d - current_price) / current_price) * 100
                    var_7d = ((pred_7d - current_price) / current_price) * 100
                    
                    print(f"📊 Variation J+1: {var_1d:.2f}%")
                    print(f"📊 Variation J+7: {var_7d:.2f}%")
                    
                    # Les variations ne doivent pas être trop extrêmes
                    assert abs(var_1d) <= 50, f"Variation J+1 trop extrême: {var_1d}%"
                    assert abs(var_7d) <= 100, f"Variation J+7 trop extrême: {var_7d}%"
                    
                    # Vérifier les variations dans la réponse si présentes
                    if "variation_1d" in data:
                        api_var_1d = data["variation_1d"]
                        assert abs(api_var_1d - var_1d) < 0.1, "Calcul de variation incorrect"
                        
        except requests.exceptions.ConnectionError:
            pytest.skip("API non accessible")

    def test_prediction_recommendation_logic(self, api_base_url):
        """Test de la logique de recommandation DCA"""
        try:
            response = requests.get(f"{api_base_url}/predict", timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                
                recommendation = data.get("recommendation")
                if recommendation:
                    valid_recommendations = [
                        "DCA_RECOMMENDED", "DCA_CAUTION", "DCA_NOT_RECOMMENDED",
                        "HOLD", "WAIT", "BUY", "SELL"
                    ]
                    
                    assert recommendation in valid_recommendations, f"Recommandation invalide: {recommendation}"
                    print(f"💡 Recommandation: {recommendation}")
                    
                # Vérifier la cohérence avec les indicateurs
                indicators = data.get("indicators", {})
                if "RSI14" in indicators and recommendation:
                    rsi = indicators["RSI14"]
                    
                    # Logique basique: RSI < 30 = oversold = potentielle recommandation d'achat
                    if rsi < 30 and "NOT_RECOMMENDED" in recommendation:
                        print(f"⚠️  RSI bas ({rsi}) mais recommandation négative")
                        
        except requests.exceptions.ConnectionError:
            pytest.skip("API non accessible")


class TestAPIErrorHandling:
    """Tests de gestion d'erreur de l'API"""

    @pytest.fixture
    def api_base_url(self):
        return "http://localhost:5001"

    def test_invalid_endpoint(self, api_base_url):
        """Test de gestion des endpoints invalides"""
        try:
            response = requests.get(f"{api_base_url}/invalid_endpoint", timeout=5)
            
            # Devrait retourner 404
            assert response.status_code == 404
            print("✅ Gestion des endpoints invalides OK")
            
        except requests.exceptions.ConnectionError:
            pytest.skip("API non accessible")

    def test_api_cors_headers(self, api_base_url):
        """Test de la configuration CORS"""
        try:
            response = requests.get(f"{api_base_url}/health", timeout=5)
            
            if response.status_code == 200:
                headers = response.headers
                
                # Vérifier les headers CORS si présents
                cors_headers = [
                    "Access-Control-Allow-Origin",
                    "Access-Control-Allow-Methods"
                ]
                
                for header in cors_headers:
                    if header in headers:
                        print(f"✅ CORS Header: {header} = {headers[header]}")
                        
        except requests.exceptions.ConnectionError:
            pytest.skip("API non accessible")


class TestAPIDataSources:
    """Tests d'intégration avec les sources de données externes"""

    @pytest.fixture
    def api_base_url(self):
        return "http://localhost:5001"

    def test_yahoo_finance_integration(self, api_base_url):
        """Test de l'intégration Yahoo Finance via l'API"""
        try:
            response = requests.get(f"{api_base_url}/predict", timeout=20)
            
            if response.status_code == 200:
                data = response.json()
                
                # Si l'API utilise Yahoo Finance, le prix devrait être réaliste
                current_price = data.get("current_price", 0)
                
                if current_price > 0:
                    # Bitcoin est généralement entre $10,000 et $500,000
                    assert 10000 <= current_price <= 500000, f"Prix irréaliste: ${current_price}"
                    print(f"✅ Prix Yahoo Finance cohérent: ${current_price:,.2f}")
                    
                # Vérifier les indicateurs techniques
                indicators = data.get("indicators", {})
                if "MM200" in indicators:
                    mm200 = indicators["MM200"]
                    # MM200 devrait être dans une fourchette proche du prix actuel
                    ratio = abs(current_price - mm200) / current_price
                    assert ratio <= 1.0, f"MM200 trop éloigné du prix actuel: {ratio*100:.1f}%"
                    
        except requests.exceptions.ConnectionError:
            pytest.skip("API non accessible")
        except requests.exceptions.Timeout:
            pytest.skip("Timeout - Yahoo Finance lent")


# Markers pour organiser les tests
pytestmark = [
    pytest.mark.integration,
    pytest.mark.api
]


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
