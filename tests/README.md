# 🧪 Suite de Tests CryptoViz

Cette suite de tests complète valide toutes les fonctionnalités de la plateforme d'analyse Bitcoin CryptoViz.

## 📋 Structure des Tests

### 🔬 Tests Unitaires

**`test_data_loader.py`** - Tests du module de chargement de données
- ✅ Connexion base de données PostgreSQL
- ✅ Chargement et transformation des données
- ✅ Renommage des colonnes (EN → FR)  
- ✅ Filtrage par dates
- ✅ Gestion des erreurs et cas limites

**`test_prediction_service.py`** - Tests du service de prédiction ML
- ✅ Récupération des données Yahoo Finance
- ✅ Algorithmes de prédiction (1 jour, 7 jours, 30 jours)
- ✅ Calcul des indicateurs techniques (RSI, MM200)
- ✅ Génération des recommandations DCA
- ✅ Validation des fourchettes et cohérence

**`test_api_backend.py`** - Tests de l'API Flask Backend
- ✅ Endpoints `/health` et `/predict`
- ✅ Format des réponses JSON
- ✅ Gestion d'erreurs et codes de statut
- ✅ Headers CORS et sécurité
- ✅ Performance et temps de réponse

### 🔗 Tests d'Intégration

**`test_integration.py`** - Tests de bout en bout
- ✅ Communication entre services Docker
- ✅ Pipeline complet de données (DB → API → Frontend)
- ✅ Cohérence des données entre composants
- ✅ Santé des services (Streamlit, API, PostgreSQL, pgAdmin)
- ✅ Workflow de prédiction complet