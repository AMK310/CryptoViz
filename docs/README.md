# 🚀 CryptoViz - Plateforme Complète d'Analyse Bitcoin

Une plateforme avancée d'analyse Bitcoin intégrant ETL automatisé, machine learning, et interface utilisateur interactive pour la prise de décision d'investissement éclairée.

## 📋 Table des Matières

1. [🎯 Vue d'ensemble](#-vue-densemble)
2. [✨ Fonctionnalités](#-fonctionnalités)
3. [🏗️ Architecture](#️-architecture)
4. [📋 Prérequis](#-prérequis)
5. [🚀 Installation et Démarrage](#-installation-et-démarrage)
6. [📊 Initialisation des Données](#-initialisation-des-données)
7. [🌐 Accès aux Services](#-accès-aux-services)
8. [📱 Guide d'utilisation](#-guide-dutilisation)
9. [🛠️ Commandes Utiles](#️-commandes-utiles)
10. [🔧 Développement](#-développement)
11. [📁 Structure du Projet](#-structure-du-projet)
12. [🆘 Dépannage](#-dépannage)

## 🎯 Vue d'ensemble

CryptoViz est une solution complète d'analyse Bitcoin qui combine :

- **📈 Pipeline ETL automatisé** avec Dagster pour la collecte de données multi-sources
- **🤖 Prédictions ML** avec modèles LSTM pour les prévisions de prix (J+1, J+7, J+30)
- **📊 Dashboard interactif** Streamlit avec 9 pages d'analyse spécialisées
- **🔗 API REST** Flask pour les prédictions et recommandations ML
- **🗄️ Base de données PostgreSQL** pour la persistance des données
- **🛠️ Interface d'administration** pgAdmin4 pour la gestion de base

## ✨ Fonctionnalités

### 📊 **Données et Indicateurs**
- **Prix en temps réel** : Bitcoin et métriques de marché
- **Indicateurs techniques** : RSI14, MM200, MVRV Z-Score, NVT, Puell Multiple
- **Sentiment de marché** : Fear & Greed Index, Social Index
- **Métriques on-chain** : Adresses actives, transactions, hash rate
- **Données macroéconomiques** : Corrélations avec marchés traditionnels

### 🤖 **Intelligence Artificielle**
- **Prédictions multi-horizons** : Prix J+1, J+7, J+30
- **Modèle LSTM** : Deep learning pour l'analyse temporelle
- **Recommandations DCA** : Suggestions d'achat basées sur les indicateurs
- **API REST** : Intégration facile des prédictions ML

### 📱 **Interface Utilisateur**
- **9 pages spécialisées** : Analyse complète du marché Bitcoin
- **Visualisations interactives** : Graphiques Plotly avec zones colorées
- **Tables téléchargeables** : Export des données pour analyse
- **Guide stratégique DCA** : Formation complète à l'investissement systématique
- **Simulateur d'investissement** : Calculs de performance et coûts

### 🔄 **Automatisation**
- **Collecte automatique** : APIs multiples (CoinGecko, Alternative.me, etc.)
- **Pipeline orchestré** : Dagster pour l'ETL et le monitoring
- **Containerisation** : Docker Compose pour déploiement simplifié
- **Monitoring intégré** : Health checks et logs centralisés

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   APIs Externes │    │   Dagster ETL   │    │   PostgreSQL    │
│                 │───▶│                 │───▶│                 │
│ • CoinGecko     │    │ • Extraction    │    │ • Données       │
│ • Alternative.me│    │ • Transformation│    │ • Persistance   │
│ • Blockchain.info│   │ • Chargement    │    │                 │
│ • Yahoo Finance │    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │                       │
                                ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │   Flask ML API  │    │   Streamlit UI  │
                       │                 │    │                 │
                       │ • Prédictions   │◀───│ • 9 Pages       │
                       │ • LSTM Model    │    │ • Visualisation │
                       │ • Recommandations│   │ • Guide DCA     │
                       └─────────────────┘    └─────────────────┘
                                              │
                                              ▼
                                     ┌─────────────────┐
                                     │   pgAdmin4      │
                                     │                 │
                                     │ • Administration│
                                     │ • Monitoring DB │
                                     └─────────────────┘
```

## 📋 Prérequis

- **Docker Desktop** : [Télécharger ici](https://www.docker.com/products/docker-desktop/)
- **Git** : Pour cloner le repository
- **8 GB RAM minimum** : Pour faire tourner tous les services
- **Kubernetes activé** dans Docker Desktop (optionnel, selon mémoire utilisateur)

## 🚀 Installation et Démarrage

### 1. 📥 Cloner le projet
```bash
git clone <repository-url>
cd cryptoViz
```

### 2. ⚙️ Configuration des variables d'environnement
```bash
# Copier le template
cp env.txt .env

# Éditer .env avec vos valeurs
# Obligatoire à modifier :
ETL_USER_POSTGRESQL=your_username
ETL_PSWD_POSTGRESQL=your_secure_password
PGADMIN_DEFAULT_EMAIL=admin@admin.com
PGADMIN_DEFAULT_PASSWORD=your_admin_password
```

### 3. 🐳 Démarrage des services
```bash
# Construction et démarrage de tous les services
docker-compose up --build -d

# Vérifier le statut
docker-compose ps
```

## 📊 Initialisation des Données

### 1. 🎯 Matérialisation Dagster
1. Ouvrir **Dagster UI** : http://localhost:3000
2. Aller dans **"Assets"**
3. **Matérialiser dans l'ordre** :
   ```
   1. assets_load (APIs externes)
   2. assets_history (transformations)
   3. assets_price (données de marché)
   ```

### 2. 🧹 Nettoyage du cache
- Dans **Streamlit** : Menu → **Clear cache**
- Rafraîchir la page

## 🌐 Accès aux Services

| Service | URL | Description |
|---------|-----|-------------|
| **Streamlit Dashboard** | http://localhost:8501 | Interface principale d'analyse |
| **Dagster UI** | http://localhost:3000 | Orchestration et monitoring ETL |
| **pgAdmin4** | http://localhost:5050 | Administration PostgreSQL |
| **Flask API** | http://localhost:5001 | API ML (prédictions) |
| **PostgreSQL** | localhost:5432 | Base de données (accès direct) |

### 🔑 Identifiants par défaut
- **pgAdmin4** : Configuré dans votre fichier `.env`
- **PostgreSQL** : Connexion automatique via pgAdmin4

## 📱 Guide d'utilisation

### 📄 **Pages Streamlit Disponibles**

1. **🏠 Accueil** : Vue d'ensemble et navigation
2. **📚 Contexte & Histoire Bitcoin** : Background et contexte historique
3. **💰 Explication Stratégie** : Guide complet DCA avec simulateur
4. **🌍 Indicateurs Macroéconomiques** : Corrélations marchés traditionnels
5. **📊 Indicateurs Techniques** : RSI, MM200, MVRV Z-Score avec rainbow charts
6. **⛓️ Indicateurs On-Chain** : Métriques blockchain natives
7. **😨 Sentiment Marché** : Fear & Greed Index, Social Index
8. **💼 Portefeuille** : Suivi et simulation d'investissements
9. **🤖 Recommandations** : Prédictions ML et conseils DCA automatisés

### 🎯 **Fonctionnalités Clés**

#### 📈 Visualisations Avancées
- **Rainbow Charts** : Zones colorées pour interpréter les indicateurs
- **Graphiques interactifs** : Zoom, hover, export
- **Tables téléchargeables** : Export CSV pour analyses externes

#### 🤖 Prédictions ML
- **Horizon multi-temporel** : J+1, J+7, J+30
- **Variations calculées** : Pourcentages de hausse/baisse prévus
- **Indicateurs techniques** : MM200 et RSI14 en temps réel
- **Recommandations DCA** : Acheter, attendre, ou réduire

#### 💡 Guide Stratégique
- **Formation DCA complète** : Pourquoi, comment, quand
- **Comparaison plateformes** : Binance+Ledger vs Trade Republic
- **Simulateur interactif** : Calculs de performance sur 5+ ans
- **Planning mensuel** : Routine optimisée pour investissements

## 🛠️ Commandes Utiles

### 📊 Monitoring et Logs
```bash
# Voir tous les logs en temps réel
docker-compose logs -f

# Logs d'un service spécifique
docker-compose logs -f streamlit_app
docker-compose logs -f dagster_ui
docker-compose logs -f bitcoin-api

# Statut des services
docker-compose ps
```

### 🔄 Gestion des Services
```bash
# Redémarrer un service spécifique
docker-compose restart streamlit_app

# Redémarrer tous les services
docker-compose restart

# Arrêter tous les services
docker-compose down

# Arrêter et supprimer les volumes (ATTENTION : perte de données)
docker-compose down -v
```

### 🗄️ Accès Base de Données
```bash
# Connexion directe PostgreSQL
docker exec -it cryptoviz_db psql -U cryptoviz_user -d CryptoViz

# Backup de la base
docker exec cryptoviz_db pg_dump -U cryptoviz_user CryptoViz > backup.sql

# Restore de la base
docker exec -i cryptoviz_db psql -U cryptoviz_user CryptoViz < backup.sql
```

## 🔧 Développement

### 🐍 Développement Local (Optionnel)

#### Streamlit
```bash
cd front_end_streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

#### Dagster
```bash
cd platform_dagster
pip install -r requirements.txt
dagster dev -f definitions.py
```

#### Flask API
```bash
cd backend
pip install -r requirements.txt
python start_backend.py
```

### 🧪 Ajout de Nouvelles Fonctionnalités

#### Nouvelle Page Streamlit
1. Créer `front_end_streamlit_app/pages/X_Nom_Page.py`
2. Suivre la convention de nommage numérotée
3. Redémarrer le service Streamlit

#### Nouvel Asset Dagster
1. Créer/modifier dans `platform_dagster/assets/`
2. Ajouter aux `definitions.py`
3. Redémarrer Dagster

#### Nouvelle Route API
1. Ajouter dans `backend/api.py`
2. Implémenter la logique dans `backend/services/`
3. Redémarrer le service `bitcoin-api`

## 📁 Structure du Projet

```
cryptoViz/
├── 📋 docker-compose.yml                    # Orchestration Docker Compose
├── 📋 env.txt                              # Template variables d'environnement
├── 📋 pgadmin_servers.json                 # Configuration pgAdmin4
├── 
├── 🔧 platform_dagster/                    # Pipeline ETL avec Dagster
│   ├── assets/                             # Assets Dagster
│   │   ├── assets_history.py              # Données historiques et métriques
│   │   ├── assets_price.py                # Données de prix et marché
│   │   └── assets_load.py                 # Chargement et APIs externes
│   ├── definitions.py                      # Définitions et orchestration
│   ├── resources.py                        # Ressources externes (APIs)
│   ├── workspace.yaml                      # Configuration workspace
│   ├── requirements.txt                    # Dépendances Python
│   └── Dockerfile                          # Image Docker Dagster
│
├── 🖥️ front_end_streamlit_app/             # Interface utilisateur Streamlit
│   ├── app.py                              # Application principale
│   ├── pages/                              # Pages spécialisées (9 pages)
│   │   ├── 1_Contexte_Histoire_Bitcoin.py # Contexte historique
│   │   ├── 2_Explication_Stratégie.py     # Guide DCA complet
│   │   ├── 3_Indicateurs_Macroeconomiques.py # Macro
│   │   ├── 4_Indicateurs_Techniques.py    # Analyse technique
│   │   ├── 5_Indicateurs_On_Chain.py      # Métriques blockchain
│   │   ├── 6_Sentiment_Marche.py          # Fear & Greed Index
│   │   ├── 7_Portefeuille.py              # Suivi investissements
│   │   ├── 8_Recommendations.py           # ML et recommandations
│   │   └── 9_Feedback.py                  # Retours utilisateurs
│   ├── utils/                              # Utilitaires et helpers
│   │   └── data_loader.py                 # Fonctions de chargement données
│   ├── config.toml                         # Configuration Streamlit
│   ├── requirements.txt                    # Dépendances Python
│   └── Dockerfile                          # Image Docker Streamlit
│
├── 🤖 backend/                             # API Machine Learning Flask
│   ├── api.py                              # Endpoints REST
│   ├── services/                           # Logique métier ML
│   │   └── prediction_service.py          # Service prédictions LSTM
│   ├── utils/                              # Utilitaires backend
│   │   └── data_loader.py                 # Chargement données (backend)
│   ├── requirements.txt                    # Dépendances Python ML
│   └── Dockerfile                          # Image Docker Flask
│
├── 🧠 models/                              # Modèles Machine Learning
│   └── bitcoin_lstm_model.h5              # Modèle LSTM pré-entraîné
│
├── 📖 docs/                               # Documentation
│   ├── README.md                          # Documentation principale
│   └── architecture.md                    # Architecture détaillée
│
└── 🚀 start_backend.py                    # Point d'entrée API Flask
```

## 🆘 Dépannage

### ❌ **Problèmes Courants**

#### 🔗 Erreur de connexion API ML
```bash
# Vérifier le statut du service
docker-compose ps bitcoin-api

# Vérifier les logs
docker-compose logs bitcoin-api

# Rebuilder si nécessaire
docker-compose up bitcoin-api --build -d
```

#### 🗄️ Problème de base de données
```bash
# Vérifier PostgreSQL
docker-compose ps cryptoviz_db

# Logs PostgreSQL
docker-compose logs cryptoviz_db

# Test de connexion
docker exec cryptoviz_db pg_isready -U cryptoviz_user
```

#### 📊 Données manquantes dans Streamlit
1. **Matérialiser les assets** dans Dagster UI
2. **Vider le cache** Streamlit (Menu → Clear cache)
3. **Redémarrer** le service Streamlit

#### 🐳 Problèmes Docker
```bash
# Nettoyage complet (ATTENTION : supprime tout)
docker-compose down -v
docker system prune -f
docker-compose up --build -d

# Vérifier l'espace disque
docker system df
```

### 🔧 **Commandes de Diagnostic**

```bash
# Santé générale des services
docker-compose ps

# Utilisation des ressources
docker stats

# Logs en temps réel
docker-compose logs -f --tail=100

# Vérification réseau
docker network ls
docker network inspect cryptoviz-fa6b01c4a9e3b0591bae091e4b5c3d1d0dc95b2b_bitcoin-network
```

### 📞 **Support**

Pour des problèmes persistants :
1. **Vérifier les logs** avec les commandes ci-dessus
2. **Redémarrer les services** concernés
3. **Consulter la documentation** d'architecture
4. **Nettoyer et reconstruire** en dernier recours

---

## 🧪 **Tests et Qualité**

### 🔍 **Suite de Tests Complète**

Le projet inclut une suite de tests robuste couvrant tous les composants critiques :

#### **Types de Tests Implémentés**

**🗄️ Tests Base de Données (`test_database.py`)**
- Connectivité PostgreSQL en mode Docker
- Validation des tables et des données Dagster
- Tests de requêtes et de performance
- Vérification de l'intégrité des données

**🔌 Tests API Backend (`test_api_real.py`)**
- Endpoints Flask (`/health`, `/predict`)
- Validation des réponses JSON
- Tests de performance et temps de réponse
- Gestion des erreurs et CORS
- Intégration Yahoo Finance et modèle ML

**🤖 Tests Modèle ML (`test_ml_model.py`)**
- Existence et chargement du modèle TensorFlow
- Validation des prédictions Bitcoin
- Tests de performance du service de prédiction
- Gestion des dépendances (TensorFlow, scikit-learn)

**🖥️ Tests Interface Streamlit (`test_streamlit_docker.py`)**
- Connectivité de l'application
- Structure multi-pages
- Intégration Docker
- Validation du contenu HTML

#### **Exécution des Tests**

**🚀 Commande Rapide (Recommandée)**
```bash
# 1. Configuration environnement de test (première fois uniquement)
python tests/setup_test_env.py

# 2. Suite complète optimisée - format propre
python tests/run_tests_working.py
```

**🔧 Tests Individuels**
```bash
# Base de données
python -m pytest tests/test_database.py --tb=no -q

# API Backend
python -m pytest tests/test_api_real.py --tb=no -q

# Modèle ML
python -m pytest tests/test_ml_model.py --tb=no -q

# Interface Streamlit
python -m pytest tests/test_streamlit_docker.py --tb=no -q
```

**📊 Avec Couverture de Code**
```bash
python -m pytest tests/ --cov=front_end_streamlit_app --cov=backend --cov-report=term-missing --tb=no -q
```

#### **Résultats Attendus (Docker Actif)**

```
📊 RÉSUMÉ DES TESTS
================================================================================
📝 Total des tests: 5
✅ Réussites: 5
❌ Échecs: 0
📈 Taux de réussite: 100.0%
⏱️  Temps total: ~26s

🔍 DÉTAIL DES RÉSULTATS:
✅ Tests Base de Données PostgreSQL: SUCCÈS (~8s)
✅ Tests API Backend Flask: SUCCÈS (~3s)
✅ Tests Modèle Machine Learning: SUCCÈS (~3s)
✅ Tests Application Streamlit: SUCCÈS (~2s)
✅ Couverture de Code: SUCCÈS (~10s)
```

#### **Prérequis pour les Tests**

- ✅ **Docker Desktop** en fonctionnement
- ✅ **Services CryptoViz** démarrés (`docker-compose up -d`)
- ✅ **Environnement virtuel dédié** (créé automatiquement par `python tests/setup_test_env.py`)
- ✅ **Python 3.8+** compatible

#### **Guide Détaillé**

Pour plus d'informations sur la configuration et le dépannage des tests :
📖 **[Guide Complet des Tests](tests/GUIDE_TESTS.md)**

### 🎯 **Options Avancées de Test**

```bash
# Tests par catégorie
python -m pytest -m "database" --tb=no -q      # Tests DB uniquement
python -m pytest -m "api" --tb=no -q           # Tests API uniquement
python -m pytest -m "integration" --tb=no -q   # Tests d'intégration
python -m pytest -m "docker" --tb=no -q        # Tests nécessitant Docker

# Mode verbeux pour debugging
python -m pytest tests/test_api_real.py -v -s

# Tests en parallèle (plus rapide)
python -m pytest tests/ -n auto --tb=no -q
```

### 📈 **Métriques de Qualité**

- **Couverture de code** : Backend ~85%, Frontend ~70%
- **Temps d'exécution** : Suite complète < 30 secondes
- **Fiabilité** : 100% de succès avec Docker actif
- **Détection d'erreurs** : Validation automatique des composants critiques

---

## 🏆 **Fonctionnalités Avancées**

### 🎯 **Intégration Complète**
- **Pipeline automatisé** : De la collecte à la visualisation
- **ML en temps réel** : Prédictions actualisées selon données récentes
- **Interface adaptative** : Responsive design pour tous écrans
- **Export de données** : CSV, visualisations, rapports

### 🚀 **Performance et Fiabilité**
- **Containerisation** : Isolation et reproductibilité
- **Health checks** : Monitoring automatique des services
- **Persistance** : Données sauvegardées via volumes Docker
- **Évolutivité** : Architecture modulaire pour ajouts futurs

**CryptoViz** vous offre une plateforme complète pour analyser Bitcoin et prendre des décisions d'investissement éclairées basées sur des données réelles et des prédictions ML avancées. 🚀