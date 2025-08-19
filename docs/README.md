# 🚀 CryptoViz - Plateforme d'Analyse Bitcoin

**CryptoViz** est une plateforme complète d'analyse Bitcoin intégrant ETL automatisé, machine learning, et interface utilisateur interactive pour la prise de décision d'investissement éclairée.

## 📋 Table des Matières

1. [🎯 Vue d'ensemble](#-vue-densemble)
2. [✨ Fonctionnalités Principales](#-fonctionnalités-principales)
3. [🏗️ Architecture](#-architecture)
4. [📋 Prérequis](#-prérequis)
5. [🚀 Installation Rapide](#-installation-rapide)
6. [📊 Utilisation](#-utilisation)
7. [🔧 Développement](#-développement)
8. [🧪 Tests](#-tests)
9. [📁 Structure du Projet](#-structure-du-projet)
10. [🆘 Support](#-support)

---

## 🎯 Vue d'ensemble

CryptoViz combine plusieurs technologies modernes pour créer une solution d'analyse Bitcoin complète :

- **📈 Pipeline ETL automatisé** avec Dagster pour la collecte multi-sources
- **🤖 IA et Prédictions** avec modèles LSTM pour les prévisions de prix
- **📊 Dashboard interactif** Streamlit avec 9 pages d'analyse spécialisées
- **🔗 API REST** Flask pour les prédictions et recommandations ML
- **🗄️ Base de données PostgreSQL** pour la persistance des données
- **🛠️ Interface d'administration** pgAdmin4 pour la gestion

### 🎯 Objectifs
- **Démocratiser l'analyse Bitcoin** avec des outils accessibles
- **Fournir des prédictions fiables** basées sur des données réelles
- **Éduquer sur la stratégie DCA** (Dollar Cost Averaging)
- **Centraliser les métriques** techniques, on-chain et sentiment

---

## ✨ Fonctionnalités Principales

### 📊 **Analyse de Données Avancée**
- **Prix en temps réel** : Bitcoin avec historique complet
- **Indicateurs techniques** : RSI14, MM200, MVRV Z-Score, NVT, Puell Multiple
- **Sentiment de marché** : Fear & Greed Index, Social Index
- **Métriques on-chain** : Adresses actives, transactions, hash rate
- **Données macroéconomiques** : Corrélations avec marchés traditionnels

### 🤖 **Intelligence Artificielle**
- **Prédictions multi-horizons** : Prix à J+1, J+7, J+30
- **Modèle LSTM avancé** : Deep learning pour analyse temporelle
- **Recommandations DCA** : Acheter, attendre, ou réduire selon indicateurs
- **Confiance du modèle** : Score de fiabilité des prédictions
- **API REST** : Intégration facile des prédictions

### 📱 **Interface Utilisateur Complète**

#### 🏠 **Pages Spécialisées (9 au total)**
1. **📚 Contexte & Histoire Bitcoin** : Formation et contexte historique
2. **💰 Stratégie DCA** : Guide complet avec simulateur d'investissement
3. **🌍 Indicateurs Macroéconomiques** : Corrélations avec économie mondiale
4. **📊 Indicateurs Techniques** : RSI, MM200, MVRV avec rainbow charts
5. **⛓️ Indicateurs On-Chain** : Métriques blockchain natives
6. **😨 Sentiment Marché** : Fear & Greed Index, analyse émotionnelle
7. **💼 Portefeuille** : Suivi et simulation d'investissements DCA
8. **🤖 Recommandations** : Prédictions ML et conseils automatisés
9. **📝 Feedback** : Retours utilisateurs et suggestions

#### 🎨 **Visualisations Interactives**
- **Rainbow Charts** : Zones colorées pour interpréter les indicateurs
- **Graphiques Plotly** : Zoom, hover, export en haute qualité
- **Tables téléchargeables** : Export CSV pour analyses externes
- **Responsive design** : Compatible mobile et desktop

### 🔄 **Automatisation Complète**
- **Collecte automatique** : APIs multiples (CoinGecko, Alternative.me, etc.)
- **Pipeline orchestré** : Dagster pour ETL et monitoring
- **Containerisation** : Docker Compose pour déploiement simplifié
- **Health monitoring** : Surveillance automatique des services

---

## 🏗️ Architecture

### 📐 Vue d'ensemble Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   🌐 APIs       │    │   🔄 Dagster    │    │   🗄️ PostgreSQL │
│   Externes      │───▶│   Pipeline ETL  │───▶│   Base Données  │
│                 │    │                 │    │                 │
│ • CoinGecko     │    │ • Extraction    │    │ • Persistance   │
│ • Alternative.me│    │ • Transformation│    │ • Indexation    │
│ • Blockchain.io │    │ • Chargement    │    │ • Optimisation  │
│ • Yahoo Finance │    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │                       │
                                ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │   🤖 Flask API  │    │   🖥️ Streamlit  │
                       │   ML Backend    │◀───│   Frontend UI   │
                       │                 │    │                 │
                       │ • Prédictions   │    │ • 9 Pages       │
                       │ • LSTM Model    │    │ • Visualisation │
                       │ • Recommandations│   │ • Interaction   │
                       └─────────────────┘    └─────────────────┘
                                              │
                                              ▼
                                     ┌─────────────────┐
                                     │   🛠️ pgAdmin4   │
                                     │   Administration│
                                     │                 │
                                     │ • Gestion DB    │
                                     │ • Monitoring    │
                                     └─────────────────┘
```

### 🐳 Services Docker

| Service | Description | Port | Technologie |
|---------|------------|------|-------------|
| **cryptoviz_db** | Base de données principale | 5432 | PostgreSQL 17.5 |
| **pgadmin** | Interface d'administration | 5050 | pgAdmin4 |
| **dagster_ui** | Interface pipeline ETL | 3000 | Dagster WebUI |
| **dagster_daemon** | Orchestration automatique | - | Dagster Daemon |
| **bitcoin-api** | API prédictions ML | 5001 | Flask + TensorFlow |
| **streamlit_app** | Interface utilisateur | 8501 | Streamlit + Plotly |

---

## 📋 Prérequis

### 🔧 Système
- **Docker Desktop** : [Télécharger ici](https://www.docker.com/products/docker-desktop/)
- **Git** : Pour cloner le repository
- **8 GB RAM minimum** : Pour faire tourner tous les services
- **Espace disque** : 5 GB pour images Docker et données

### 💻 Compatibilité
- **Windows 10/11** : Docker Desktop + WSL2
- **macOS** : Docker Desktop (Intel/Apple Silicon)
- **Linux** : Docker + Docker Compose

---

## 🚀 Installation Rapide

### 1. 📥 Cloner le projet
```bash
git clone https://github.com/votre-username/cryptoviz.git
cd cryptoviz
```

### 2. ⚙️ Configuration
```bash
# Copier le template de configuration
cp env.txt .env

# Éditer les variables d'environnement (OBLIGATOIRE)
nano .env  # ou votre éditeur préféré
```

**Variables à modifier dans `.env` :**
```bash
# Base de données PostgreSQL
ETL_USER_POSTGRESQL=votre_utilisateur
ETL_PSWD_POSTGRESQL=votre_mot_de_passe_securise

# pgAdmin4
PGADMIN_DEFAULT_EMAIL=admin@cryptoviz.com
PGADMIN_DEFAULT_PASSWORD=votre_mot_de_passe_admin
```

### 3. 🐳 Démarrage
```bash
# Construction et démarrage de tous les services
docker-compose up --build -d

# Vérifier le statut des services
docker-compose ps
```

### 4. 📊 Initialisation des données
1. **Ouvrir Dagster UI** : http://localhost:3000
2. Aller dans **"Assets"**
3. **Matérialiser dans l'ordre** :
   - `assets_load` (données APIs externes)
   - `assets_history` (transformations et calculs)
   - `assets_price` (données de marché)

### 5. ✅ Vérification
- **Streamlit** : http://localhost:8501 ✨
- **Dagster** : http://localhost:3000 📊
- **pgAdmin** : http://localhost:5050 🛠️
- **API ML** : http://localhost:5001/health 🤖

---

## 📊 Utilisation

### 🌐 Accès aux Services

| Service | URL | Identifiants |
|---------|-----|-------------|
| **🖥️ Streamlit Dashboard** | http://localhost:8501 | Accès direct |
| **📊 Dagster ETL** | http://localhost:3000 | Accès direct |
| **🛠️ pgAdmin4** | http://localhost:5050 | Voir `.env` |
| **🤖 API ML** | http://localhost:5001 | Accès direct |

### 📱 Guide des Pages Streamlit

#### 1. **📚 Contexte & Histoire Bitcoin**
- Histoire et contexte du Bitcoin
- Événements marquants du marché
- Comprendre la volatilité

#### 2. **💰 Stratégie DCA (Dollar Cost Averaging)**
- **Guide complet** : Qu'est-ce que le DCA ?
- **Simulateur interactif** : Calculs de performance
- **Comparaison plateformes** : Binance vs Trade Republic
- **Planning mensuel** : Routine d'investissement optimisée

#### 3. **🌍 Indicateurs Macroéconomiques**
- Corrélations avec marchés traditionnels
- Impact événements économiques
- Analyse sentiment institutionnel

#### 4. **📊 Indicateurs Techniques**
- **RSI14** : Force relative avec rainbow chart
- **MM200** : Moyenne mobile 200 jours
- **MVRV Z-Score** : Indicateur de surévaluation/sous-évaluation

#### 5. **⛓️ Indicateurs On-Chain**
- Adresses actives uniques
- Volume de transactions
- Hash rate et sécurité réseau

#### 6. **😨 Sentiment Marché**
- **Fear & Greed Index** : Émotions du marché (0-100)
- Analyse sentiment social
- Indicateurs comportementaux

#### 7. **💼 Portefeuille**
- Simulation investissements DCA
- Calcul performances historiques
- Projection future basée sur stratégie

#### 8. **🤖 Recommandations**
- **Prédictions ML** : Prix J+1, J+7, J+30
- **Recommandations DCA** : Acheter/Attendre/Réduire
- **Confiance du modèle** : Score de fiabilité
- **Analyse technique** : RSI et MM200 temps réel

#### 9. **📝 Feedback**
- Retours utilisateurs
- Suggestions d'amélioration
- Support technique

### 🎨 Fonctionnalités Avancées

#### 📈 Rainbow Charts
Les graphiques utilisent des **zones colorées** pour interpréter facilement les indicateurs :
- 🟢 **Vert** : Zone d'achat recommandée
- 🟡 **Jaune** : Zone neutre
- 🔴 **Rouge** : Zone de prudence/vente

#### 📊 Export de Données
- **Format CSV** : Toutes les tables sont téléchargeables
- **Graphiques** : Export PNG/SVG haute qualité
- **Rapports** : Génération automatique d'analyses

---

## 🔧 Développement

### 🐍 Environnement Local (Optionnel)

#### Streamlit Frontend
```bash
cd front_end_streamlit_app
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

#### Flask API Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python start_backend.py
```

#### Dagster ETL
```bash
cd platform_dagster
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
dagster dev -f definitions.py
```

### 🛠️ Ajout de Nouvelles Fonctionnalités

#### Nouvelle Page Streamlit
1. Créer `front_end_streamlit_app/pages/X_Nom_Page.py`
2. Suivre la convention de nommage numérotée
3. Redémarrer : `docker-compose restart streamlit_app`

#### Nouvel Asset Dagster
1. Modifier dans `platform_dagster/assets/`
2. Ajouter aux `definitions.py`
3. Redémarrer : `docker-compose restart dagster_ui dagster_daemon`

#### Nouvelle Route API
1. Ajouter dans `backend/api.py`
2. Implémenter dans `backend/services/`
3. Redémarrer : `docker-compose restart bitcoin-api`

### 🔄 Commandes Utiles

#### Monitoring
```bash
# Logs en temps réel de tous les services
docker-compose logs -f

# Logs d'un service spécifique
docker-compose logs -f streamlit_app
docker-compose logs -f bitcoin-api

# Statut et santé des services
docker-compose ps
docker stats
```

#### Maintenance
```bash
# Redémarrer un service
docker-compose restart streamlit_app

# Redémarrer tous les services
docker-compose restart

# Arrêter tous les services
docker-compose down

# Reconstruction complète
docker-compose down -v  # ATTENTION: supprime les données
docker-compose up --build -d
```

#### Base de Données
```bash
# Accès direct PostgreSQL
docker exec -it cryptoviz_db psql -U cryptoviz_user -d CryptoViz

# Backup complet
docker exec cryptoviz_db pg_dump -U cryptoviz_user CryptoViz > backup_$(date +%Y%m%d).sql

# Restore
docker exec -i cryptoviz_db psql -U cryptoviz_user CryptoViz < backup.sql
```

---

## 🧪 Tests

CryptoViz inclut une **suite de tests complète** validant tous les composants critiques.

### 🚀 Exécution Rapide (Recommandée)
```bash
# 1. Configuration environnement (première fois uniquement)
python tests/setup_test_env.py

# 2. Suite complète optimisée
python tests/run_tests_working.py
```

### 🔬 Tests Détaillés

#### Types de Tests Disponibles
- **🗄️ Tests Base de Données** : Connectivité PostgreSQL, intégrité données
- **🔌 Tests API Backend** : Endpoints Flask, prédictions ML
- **🤖 Tests Modèle ML** : Chargement TensorFlow, cohérence prédictions
- **🖥️ Tests Interface** : Streamlit, pages multiples

#### Exécution par Catégorie
```bash
# Tests individuels
python -m pytest tests/test_database.py -v
python -m pytest tests/test_api_real.py -v
python -m pytest tests/test_ml_model.py -v
python -m pytest tests/test_streamlit_docker.py -v

# Tests avec couverture
python -m pytest tests/ --cov=. --cov-report=html
```

### 📊 Résultats Attendus
```
📊 RÉSUMÉ DES TESTS
================================================================================
📝 Total des tests: 5
✅ Réussites: 5
❌ Échecs: 0
📈 Taux de réussite: 100.0%
⏱️  Temps total: ~26s
```

### 📋 Prérequis Tests
- ✅ Docker Desktop actif
- ✅ Services CryptoViz démarrés (`docker-compose up -d`)
- ✅ Python 3.8+ installé

**📖 Guide détaillé** : [GUIDE_TESTS.md](tests/GUIDE_TESTS.md)

---

## 📁 Structure du Projet

```
CryptoViz/
├── 📋 docker-compose.yml              # Orchestration principale
├── 📋 env.txt                         # Template configuration
├── 📋 pgadmin_servers.json            # Configuration pgAdmin
│
├── 🔧 platform_dagster/               # Pipeline ETL Dagster
│   ├── assets/                        # Assets de données
│   │   ├── assets_history.py         # Données historiques
│   │   ├── assets_price.py           # Prix et marché
│   │   └── assets_load.py            # APIs externes
│   ├── definitions.py                 # Orchestration
│   ├── resources.py                   # Ressources externes
│   ├── workspace.yaml                 # Configuration
│   └── requirements.txt               # Dépendances
│
├── 🖥️ front_end_streamlit_app/        # Interface Streamlit
│   ├── app.py                         # Application principale
│   ├── pages/                         # 9 pages spécialisées
│   │   ├── 1_Contexte_Histoire_Bitcoin.py
│   │   ├── 2_Explication_Stratégie.py
│   │   ├── 3_Indicateurs_Macroeconomiques.py
│   │   ├── 4_Indicateurs_Techniques.py
│   │   ├── 5_Indicateurs_On_Chain.py
│   │   ├── 6_Sentiment_Marche.py
│   │   ├── 7_Portefeuille.py
│   │   ├── 8_Recommendations.py
│   │   └── 9_Feedback.py
│   ├── utils/data_loader.py           # Chargement données
│   └── requirements.txt               # Dépendances
│
├── 🤖 backend/                        # API Machine Learning
│   ├── api.py                         # Endpoints REST
│   ├── services/prediction_service.py # Service ML
│   ├── utils/data_loader.py          # Utilitaires
│   └── requirements.txt               # Dépendances
│
├── 🧠 models/                         # Modèles ML
│   └── bitcoin_lstm_model.h5         # Modèle LSTM pré-entraîné
│
├── 🧪 tests/                          # Suite de tests
│   ├── test_database.py              # Tests PostgreSQL
│   ├── test_api_real.py              # Tests API Flask
│   ├── test_ml_model.py              # Tests modèle ML
│   ├── test_streamlit_docker.py      # Tests Streamlit
│   ├── run_tests_working.py          # Exécution optimisée
│   └── GUIDE_TESTS.md                # Documentation tests
│
├── 📖 docs/                          # Documentation
│   ├── README.md                     # Documentation principale
│   ├── architecture.md               # Architecture détaillée
│   └── CICD.md                       # Pipeline CI/CD
│
└── 📊 monitoring/                    # Monitoring Prometheus/Grafana
    ├── docker-compose.yml            # Stack monitoring
    ├── grafana/dashboards/           # Dashboards pré-configurés
    └── prometheus/prometheus.yml     # Configuration métriques
```

---

## 🆘 Support

### ❌ Problèmes Courants

#### 🔗 **API ML non disponible**
```bash
# Diagnostic
docker-compose ps bitcoin-api
docker-compose logs bitcoin-api

# Solution
docker-compose restart bitcoin-api
# ou reconstruction:
docker-compose up bitcoin-api --build -d
```

#### 🗄️ **Problème base de données**
```bash
# Vérification
docker-compose ps cryptoviz_db
docker exec cryptoviz_db pg_isready -U cryptoviz_user

# Test connexion
docker-compose logs cryptoviz_db
```

#### 📊 **Données manquantes Streamlit**
1. **Matérialiser assets** dans Dagster UI (http://localhost:3000)
2. **Vider cache** Streamlit (Menu → Clear cache)
3. **Redémarrer** : `docker-compose restart streamlit_app`

#### 🐳 **Services qui ne démarrent pas**
```bash
# Diagnostic complet
docker-compose ps
docker stats

# Nettoyage et reconstruction
docker-compose down -v  # ATTENTION: supprime données
docker system prune -f
docker-compose up --build -d
```

### 🔧 Diagnostic Avancé

```bash
# Santé générale
docker-compose ps
docker system df

# Ressources système
docker stats --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}"

# Logs centralisés
docker-compose logs -f --tail=100

# Réseau Docker
docker network ls
docker network inspect cryptoviz_default
```

### 📞 Aide Supplémentaire

1. **📖 Documentation détaillée** : [architecture.md](docs/architecture.md)
2. **🧪 Guide des tests** : [GUIDE_TESTS.md](tests/GUIDE_TESTS.md)
3. **🔄 Pipeline CI/CD** : [CICD.md](docs/CICD.md)
4. **💬 Issues GitHub** : Pour signaler bugs et suggestions

### 🔄 Processus de Dépannage

1. **Vérifier les logs** avec les commandes de diagnostic
2. **Redémarrer services** concernés individuellement
3. **Consulter documentation** d'architecture pour compréhension
4. **Nettoyer et reconstruire** en dernier recours

---

## 🏆 Fonctionnalités Avancées

### 🎯 **Points Forts de CryptoViz**

- **🔄 Pipeline automatisé** : De la collecte à la visualisation
- **🤖 ML en temps réel** : Prédictions actualisées
- **📱 Interface intuitive** : Accessible aux débutants et experts
- **📊 Analyses complètes** : Technique, on-chain, sentiment, macro
- **💡 Éducation DCA** : Formation complète à l'investissement systématique
- **🔧 Architecture moderne** : Containerisée, scalable, maintenable

### 🚀 **Performance et Fiabilité**

- **Containerisation** : Isolation et reproductibilité garanties
- **Health checks** : Monitoring automatique de tous les services
- **Persistance** : Données sauvegardées via volumes Docker
- **Tests automatisés** : Suite complète pour validation continue
- **Documentation** : Architecture et usage détaillés

### 🔮 **Roadmap Future**

- **Multi-crypto** : Extension Ethereum, altcoins
- **Mobile app** : Interface native ou PWA
- **Alertes temps réel** : Notifications push, email
- **Communauté** : Partage d'analyses, forums
- **ML avancé** : Modèles ensemble, deep learning

---

**CryptoViz** vous offre une plateforme complète pour analyser Bitcoin, comprendre les marchés, et prendre des décisions d'investissement éclairées basées sur des données réelles et des prédictions ML avancées. 

🎯 **Commencez votre analyse Bitcoin dès maintenant !** 🚀