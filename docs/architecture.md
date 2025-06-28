# Architecture CryptoViz

## 🏗️ Vue d'ensemble

CryptoViz est une plateforme d'analyse de Bitcoin basée sur une architecture microservices conteneurisée avec Docker Compose.

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   APIs Externes │    │   Dagster ETL   │    │   PostgreSQL    │
│                 │───▶│                 │───▶│                 │
│ • CoinGecko     │    │ • Extraction    │    │ • Stockage      │
│ • Alternative.me│    │ • Transformation│    │ • Persistance   │
│ • Blockchain.info│   │ • Chargement    │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │                       │
                                ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │   Streamlit UI  │    │   Dagster UI    │
                       │                 │    │                 │
                       │ • Dashboard     │    │ • Monitoring    │
                       │ • Visualisation │    │ • Orchestration │
                       │ • Recommandations│   │ • Assets        │
                       └─────────────────┘    └─────────────────┘
```

## 🔧 Services Docker

### 1. Base de Données (`cryptoviz_db`)
- **Technologie** : PostgreSQL 17.5 Alpine
- **Rôle** : Stockage persistant des données transformées
- **Port** : 5432 (externe)
- **Volume** : `db_data` (persistance)
- **Réseau** : Accessible via `cryptoviz_db` (interne)

### 2. Pipeline ETL (`dagster_ui` + `dagster_daemon`)
- **Technologie** : Dagster avec workspace.yaml
- **Rôle** : Orchestration des pipelines de données
- **Port** : 3000 (UI)
- **Fonctions** :
  - Extraction depuis APIs externes
  - Transformation des données
  - Chargement en PostgreSQL
  - Monitoring et planification

### 3. Interface Utilisateur (`streamlit_app`)
- **Technologie** : Streamlit
- **Rôle** : Tableau de bord interactif
- **Port** : 8501
- **Fonctions** :
  - Visualisation des métriques
  - Analyse technique
  - Recommandations

## 📊 Flux de Données

### Phase 1 : Extraction
```python
# Assets d'extraction
json_mvrv              # MVRV Z-Score depuis bitcoin-data.com
json_unique_address    # Adresses actives depuis Blockchain.info
json_fear_and_greed    # Sentiment depuis Alternative.me
json_price_history     # Prix depuis CoinGecko
```

### Phase 2 : Transformation
```python
# Assets de transformation
dataframe_mvrv         # Nettoyage MVRV
dataframe_unique_address # Nettoyage adresses
dataframe_fear_and_greed # Nettoyage sentiment
dataframe_price_history  # Nettoyage prix
dataframe_history_indicator # Jointures et agrégations
```

### Phase 3 : Chargement
```python
# Assets de chargement
market_data           # Table des données de marché
history_metrics       # Table des métriques historiques
```

### Phase 4 : Consommation
```python
# Application Streamlit
# Requête SQL → Visualisation → Recommandations
```

## 🔄 Orchestration

### Dépendances Docker Compose
```
cryptoviz_db (PostgreSQL)
    ↓ (healthy)
dagster_ui (Dagster Interface)
    ↓ (healthy)
dagster_daemon (Dagster Background)
    ↓ (started)
streamlit_app (Interface Utilisateur)
```

### Health Checks
- **PostgreSQL** : `pg_isready` toutes les 5s
- **Dagster UI** : GraphQL endpoint toutes les 15s
- **Streamlit** : Dépend de PostgreSQL healthy

## 🔒 Sécurité

- Fichier `.env` non versionné
- Template `.env.template` fourni
- Variables sensibles isolées
- Réseau Docker interne
- Ports exposés minimaux

Cette architecture garantit une séparation claire des responsabilités, une facilité de maintenance et une évolutivité future.