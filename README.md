# 🚀 CryptoViz - Plateforme Complète d'Analyse Bitcoin

[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-orange.svg)](https://streamlit.io/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue.svg)](https://www.postgresql.org/)
[![Dagster](https://img.shields.io/badge/Dagster-ETL-purple.svg)](https://dagster.io/)

Une plateforme avancée d'analyse Bitcoin intégrant **ETL automatisé**, **machine learning**, **interface utilisateur interactive**, **monitoring**, et **tests automatisés** pour la prise de décision d'investissement éclairée.

## 🎯 Vue d'ensemble

CryptoViz est une solution complète d'analyse Bitcoin qui combine :

- **📈 Pipeline ETL automatisé** avec Dagster pour la collecte de données multi-sources
- **🤖 Prédictions ML** avec modèles LSTM pour les prévisions de prix (J+1, J+7, J+30)
- **📊 Dashboard interactif** Streamlit avec 9 pages d'analyse spécialisées
- **🔗 API REST** Flask pour les prédictions et recommandations ML
- **🗄️ Base de données PostgreSQL** pour la persistance des données
- **🛠️ Interface d'administration** pgAdmin4 pour la gestion de base
- **📊 Monitoring** Prometheus + Grafana pour l'observabilité
- **🧪 Tests automatisés** Suite complète avec 85% de couverture de code

## ✨ Fonctionnalités Principales

### 📊 **Données et Indicateurs**
- **Prix en temps réel** : Bitcoin et métriques de marché
- **Indicateurs techniques** : RSI14, MM200, MVRV Z-Score
- **Sentiment de marché** : Fear & Greed Index
- **Métriques on-chain** : Adresses actives, transactions
- **Données macroéconomiques** : Fed Funds Rate, CPI

### 🤖 **Intelligence Artificielle**
- **Prédictions multi-horizons** : Prix J+1, J+7, J+30
- **Modèle LSTM optimisé** : Deep learning pour l'analyse temporelle
- **Recommandations DCA intelligentes** : Suggestions d'achat basées sur les indicateurs
- **API REST performante** : Intégration facile des prédictions ML

### 📱 **Interface Utilisateur Avancée**
- **9 pages spécialisées** : Analyse complète du marché Bitcoin
- **Rainbow charts** : Visualisations avec zones colorées interprétatives
- **Tables téléchargeables** : Export CSV pour toutes les données
- **Simulateur DCA** : Calculs de performance et planning d'investissement
- **Portfolio manager** : Suivi complet des investissements avec analytics

## 🚀 Démarrage Rapide

### Prérequis
- **Docker Desktop** : [Télécharger ici](https://www.docker.com/products/docker-desktop/)
- **Git** : Pour cloner le repository
- **8 GB RAM minimum** : Pour faire tourner tous les services

### Installation
```bash
# 1. Cloner le repository
git clone https://github.com/AMK310/CryptoViz.git
cd CryptoViz

# 2. Configuration des variables d'environnement
cp env_template.txt .env
# Éditer .env avec vos valeurs

# 3. Démarrage des services
docker-compose up --build -d

# 4. Vérifier le statut
docker-compose ps
```

### Accès aux Services
| Service | URL | Description |
|---------|-----|-------------|
| **🏠 Streamlit Dashboard** | http://localhost:8501 | Interface principale d'analyse |
| **🔄 Dagster UI** | http://localhost:3000 | Orchestration et monitoring ETL |
| **🛠️ pgAdmin4** | http://localhost:5050 | Administration PostgreSQL |
| **🤖 Flask API** | http://localhost:5001 | API ML (prédictions) |
| **📊 Grafana** | http://localhost:3000 | Dashboards monitoring |

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   APIs Externes │    │   Dagster ETL   │    │   PostgreSQL    │
│                 │───▶│                 │───▶│                 │
│ • CoinGecko     │    │ • 9 Assets      │    │ • Données       │
│ • Bitcoin-data  │    │ • 4 Resources   │    │ • Persistance   │
│ • Blockchain.info│   │ • Orchestration │    │                 │
│ • Alternative.me│    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │                       │
                                ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │   Flask ML API  │    │   Streamlit UI  │
                       │                 │    │                 │
                       │ • Prédictions   │◀───│ • 9 Pages       │
                       │ • LSTM Model    │    │ • Visualisation │
                       │ • Recommandations│   │ • Guide DCA     │
                       │ • < 2s response │    │ • Portfolio Mgr │
                       └─────────────────┘    └─────────────────┘
```

## 📊 Pipeline ETL Dagster

### Composantes
- **4 Resources** : Connexions aux APIs externes
- **9 Assets** : Étapes de traitement ETL
- **1 Scheduler** : Planification quotidienne à 1h00
- **1 Job** : Orchestration des assets

### Flux de Données
1. **Collecte** : 4 APIs (CoinGecko, Bitcoin-data, Blockchain.info, Alternative.me)
2. **Transformation** : JSON → DataFrame → Nettoyage
3. **Agrégation** : Fusion des métriques par date
4. **Sauvegarde** : 2 tables PostgreSQL (market_data, history_metrics)

## 🤖 Machine Learning

### Modèle LSTM
- **Type** : Réseau LSTM pré-entraîné (model.h5)
- **Features** : Open, High, Low, Close, Volume, RSI14, MM200
- **Période d'entraînement** : 4 ans de données historiques
- **Performance** : MAPE 3.14% (erreur moyenne de prédiction)
- **Horizons** : J+1, J+7, J+30 jours

### Recommandations DCA
- **Basées sur** : Prédictions ML + indicateurs techniques
- **Actions** : Augmenter/Maintenir/Réduire les achats DCA
- **Intégration** : Interface Streamlit + API Flask

## 📱 Interface Utilisateur

### Pages Streamlit
1. **🏠 Accueil** : Navigation et vue d'ensemble
2. **📚 Contexte Bitcoin** : Histoire et cycles de marché
3. **💰 Stratégie DCA** : Guide complet et simulateur
4. **🌍 Macroéconomique** : Indicateurs macro (Fed, CPI)
5. **📊 Technique** : MVRV Z-Score, MM200, RSI14
6. **⛓️ On-Chain** : Métriques blockchain
7. **😨 Sentiment** : Fear & Greed Index
8. **💼 Portefeuille** : Suivi investissements
9. **🤖 Recommandations** : Prédictions ML et conseils

## 🧪 Tests et Qualité

### Suite de Tests
- **Tests Base de Données** : PostgreSQL, tables, requêtes
- **Tests API Backend** : Flask endpoints, réponses JSON
- **Tests Modèle ML** : TensorFlow, prédictions
- **Tests Interface** : Streamlit, pages multiples

### Exécution
```bash
# Suite complète
python tests/run_tests_working.py

# Résultats attendus
# ✅ Total: 5 tests | Réussites: 5 | Taux: 100% | Temps: ~26s
```

## 📊 Monitoring

### Stack Monitoring
- **Prometheus** : Collecte de métriques
- **Grafana** : Dashboards et visualisations
- **Node Exporter** : Métriques système
- **cAdvisor** : Métriques containers

### Métriques Surveillées
- **CPU Usage** : Utilisation processeur global
- **Memory Usage** : Utilisation mémoire système
- **Container Memory** : Mémoire par container CryptoViz

## 🛠️ Commandes Utiles

```bash
# Logs temps réel
docker-compose logs -f

# Statut services
docker-compose ps

# Redémarrer service
docker-compose restart streamlit_app

# Arrêter tous
docker-compose down
```

## 📁 Structure du Projet

```
CryptoViz/
├── 📋 Configuration
│   ├── docker-compose.yml          # Orchestration
│   ├── .env                        # Variables d'environnement
│   └── monitoring/                 # Stack monitoring
│
├── 🔧 ETL & Données
│   ├── platform_dagster/           # Pipeline ETL
│   └── models/                     # Modèles ML
│
├── 🖥️ Interface & API
│   ├── front_end_streamlit_app/    # 9 pages Streamlit
│   └── backend/                    # API Flask ML
│
├── 🧪 Tests & Qualité
│   └── tests/                      # Suite tests complète
│
├── 📖 Documentation
│   └── docs/                       # Guides complets
│
└── 🚀 Scripts
    └── scripts/                    # Déploiement
```

## 🆘 Dépannage

### Problèmes Courants
- **API ML indisponible** : `docker-compose up backend --build -d`
- **Données manquantes** : Matérialiser assets Dagster
- **Tests échouent** : `python tests/setup_test_env.py`

## 📈 Métriques de Performance

| Métrique | Objectif | Réalisé |
|----------|----------|---------|
| API Response Time | < 2s | ✅ ~0.8s |
| Test Coverage | > 80% | ✅ ~85% |
| Services Health | 100% | ✅ 100% |
| Pages Interface | 8+ | ✅ 9 pages |

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📞 Contact

- **GitHub** : [@AMK310](https://github.com/AMK310)
- **Projet** : [CryptoViz](https://github.com/AMK310/CryptoViz)

---

**CryptoViz** offre une plateforme complète et professionnelle pour analyser Bitcoin avec une infrastructure de niveau production. 🚀✨
