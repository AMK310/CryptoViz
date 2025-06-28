# CryptoViz - Plateforme d'Analyse Cryptomonnaies

Ce dépôt contient une plateforme complète d'analyse des données Bitcoin, comprenant un pipeline ETL avec Dagster et une interface utilisateur Streamlit.

## 📋 Sommaire

1. [Prérequis](#-prérequis)
2. [Démarrage en 3 étapes](#-démarrage-en-3-étapes)
3. [Initialisation des données](#-initialisation-des-données)
4. [Commandes utiles](#️-commandes-utiles)
5. [Développement local](#-développement-local-optionnel)
6. [Structure du projet](#-structure-du-projet)
7. [Dépannage](#-dépannage)
8. [Fonctionnalités](#-fonctionnalités)

## Prérequis

- **Docker Desktop** (recommandé pour l'ensemble de la stack) : [Télécharger Docker Desktop](https://www.docker.com/products/docker-desktop/)

## 🚀 Démarrage en 3 étapes

### 1. Configuration
```bash
# Copier le template d'environnement
cp .env.template .env

# Éditer le fichier .env avec vos identifiants
# Remplacer seulement :
# ETL_USER_POSTGRESQL=votre_user_ici
# ETL_PSWD_POSTGRESQL=votre_mot_de_passe_secret_ici
```

### 2. Lancement
```bash
# Démarrer tous les services
docker-compose up --build -d
```

### 3. Accès
- **Streamlit** : http://localhost:8501
- **Dagster** : http://localhost:3000

## 📊 Initialisation des données

1. **Ouvrir Dagster** : http://localhost:3000
2. **Aller dans "Assets"**
3. **Matérialiser** :
   - `assets_load`
   - `assets_history`
   - `assets_price`
4. **Vider le cache Streamlit** : Menu → Clear cache

## 🛠️ Commandes utiles

### Voir les logs
```bash
# Tous les services
docker-compose logs -f

# Service spécifique
docker-compose logs -f streamlit_app
docker-compose logs -f dagster_ui
```

### Arrêter les services
```bash
docker-compose down
```

### Accéder à la base de données
```bash
docker exec -it cryptoviz_db psql -U $ETL_USER_POSTGRESQL -d cryptoviz_data
```

## 🔧 Développement local (Optionnel)

### Option : Tout en local
```bash
# Installer PostgreSQL localement
# Puis modifier .env :
# ETL_POSTGRESQL_DB_HOST=localhost

# Lancer Dagster
cd platform_dagster
pip install -r requirements.txt
dagster dev -f definitions.py

# Lancer Streamlit
cd front_end_streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

## 📁 Structure du projet

```
cryptoViz-dev/
├── docker-compose.yml                    # Configuration Docker Compose
├── platform_dagster/                     # Pipeline ETL avec Dagster
│   ├── assets/                          # Assets Dagster (extraction/transformation)
│   │   ├── assets_history.py           # Données historiques et métriques
│   │   ├── assets_price.py             # Données de prix et marché
│   │   └── assets_load.py              # Chargement des données
│   ├── resources.py                     # Ressources externes (APIs)
│   ├── definitions.py                   # Définitions Dagster
│   ├── workspace.yaml                   # Configuration workspace Dagster
│   ├── requirements.txt                 # Dépendances Python Dagster
│   └── Dockerfile.dagster               # Image Docker Dagster
├── front_end_streamlit_app/             # Interface utilisateur Streamlit
│   ├── app.py                          # Application principale
│   ├── pages/                          # Pages supplémentaires
│   │   ├── 1_Dashboard.py             # Page tableau de bord
│   │   └── 2_Recommendations.py       # Page recommandations
│   ├── components/                     # Composants réutilisables
│   ├── utils/                          # Utilitaires
│   ├── config.toml                     # Configuration Streamlit
│   ├── requirements.txt                # Dépendances Python Streamlit
│   └── Dockerfile.streamlit            # Image Docker Streamlit
└── docs/                               # Documentation
    ├── README.md                       # Ce fichier
    ├── README2.md                      # Documentation supplémentaire
    └── architecture.md                 # Architecture détaillée
```

## 🆘 Dépannage

### Problème de connexion à la base de données
```bash
# Vérifier que PostgreSQL est démarré
docker-compose ps

# Vérifier les logs PostgreSQL
docker-compose logs cryptoviz_db
```

### Redémarrer complètement
```bash
docker-compose down -v
docker-compose up --build -d
```

## 🎯 Fonctionnalités

- **Collecte automatique** : Prix, métriques on-chain, sentiment
- **Analyse technique** : RSI, MVRV Z-Score, moyennes mobiles
- **Tableau de bord** : Visualisation interactive des données
- **Recommandations** : Suggestions d'achat/vente basées sur les métriques