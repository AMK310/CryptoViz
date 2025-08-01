# Architecture CryptoViz

## 🏗️ Vue d'ensemble

CryptoViz est une plateforme d'analyse Bitcoin avec prédictions ML basée sur une architecture microservices conteneurisée. Elle intègre un pipeline ETL (Dagster), un backend de prédictions ML (Flask), une interface utilisateur (Streamlit), et se connecte à une base de données PostgreSQL externe sur VM.

```
┌─────────────────┐    ┌─────────────────┐    ┌────────────────────┐
│   APIs Externes │    │   Dagster ETL   │    │   PostgreSQL (VM)  │
│                 │───▶│ (Conteneur Docker)│───▶│                    │
│ • CoinGecko     │    │ • Extraction      │    │ • Stockage         │
│ • Alternative.me│    │ • Transformation  │    │ • Persistance      │
│ • Blockchain.info│   │ • Chargement      │    │                    │
└─────────────────┘    └─────────────────┘    └────────────────────┘
                                │                       ▲
                                ▼                       │
┌─────────────────────────────────────────────────────────────────────┐
│                    Application CryptoViz                           │
│                    (Conteneur Docker Unifié)                       │
│  ┌─────────────────┐              ┌─────────────────┐              │
│  │   Streamlit UI  │◀────────────▶│  Backend Flask  │              │
│  │                 │   API Call   │                 │              │
│  │ • Dashboard     │              │ • API ML        │◀─────────────┤
│  │ • 9 Pages       │              │ • Prédictions   │   Modèle     │
│  │ • Recommandations│             │ • LSTM Service  │   LSTM       │
│  └─────────────────┘              └─────────────────┘   (.h5)      │
└─────────────────────────────────────────────────────────────────────┘
                                │                       ▲
                                ▼                       │
                       ┌─────────────────┐    ┌─────────────────┐
                       │   Dagster UI    │    │  Développeurs   │
                       │ (Conteneur Docker)│◀───│                 │
                       │                 │    │ • Configuration │
                       │ • Monitoring    │    │ • Maintenance   │
                       │ • Orchestration │    │ • Déploiement   │
                       │ • Assets        │    │                 │
                       └─────────────────┘    └─────────────────┘
```

---

## 🔧 Composants de l'Architecture

L'architecture CryptoViz combine une base de données **non conteneurisée** sur VM externe avec des services **conteneurisés** gérés par Docker Compose.

### Base de Données (`cryptoviz_db`)

- **Technologie** : **PostgreSQL 14**
- **Déploiement** : **Non conteneurisée**, installée sur Machine Virtuelle (VM) externe
- **Rôle** : Stockage persistant de toutes les données transformées
- **Port** : `5432`
- **Réseau** : Accessible via l'**adresse IP publique de la VM**
- **Utilisateurs** : `steven`, `alexandre`, `amine` (préconfigurés)

### Services Conteneurisés

#### Application CryptoViz (`cryptoviz_app`)

**Service unifié** combinant interface utilisateur et backend ML :

- **Technologies** : Streamlit + Flask + TensorFlow
- **Ports** : 
  - `8501` (Streamlit UI)
  - `5000` (Flask API)
- **Architecture interne** :
  - **Frontend Streamlit** : Interface utilisateur avec 9 pages spécialisées
  - **Backend Flask** : API REST pour les prédictions ML
  - **Service LSTM** : Traitement des prédictions de prix Bitcoin

#### Pipeline ETL (`dagster_ui` + `dagster_daemon`)

- **Technologie** : Dagster
- **Rôle** : Orchestration des pipelines de données
- **Port** : `3000` (UI)
- **Fonctions** :
  - Extraction depuis APIs externes
  - Transformation des données
  - Chargement vers PostgreSQL (VM)
  - Planification et monitoring

---

## 📊 Flux de Données

### Phase 1 : Extraction (APIs → Dagster)

**Sources de données :**
- `json_mvrv` : MVRV Z-Score depuis `bitcoin-data.com`
- `json_unique_address` : Adresses actives depuis `Blockchain.info`
- `json_fear_and_greed` : Sentiment depuis `Alternative.me`
- `json_price_history` : Prix historiques depuis `CoinGecko`

### Phase 2 : Transformation (Dagster)

**Assets de transformation :**
- `dataframe_mvrv` : Nettoyage de l'indicateur MVRV
- `dataframe_unique_address` : Nettoyage adresses actives Bitcoin
- `dataframe_fear_and_greed` : Nettoyage sentiment de marché
- `dataframe_price_history` : Nettoyage prix Bitcoin
- `dataframe_history_indicator` : Jointures et agrégations

### Phase 3 : Chargement (Dagster → PostgreSQL VM)

**Tables créées :**
- `market_data` : Données de marché Bitcoin
- `history_metrics` : Métriques historiques consolidées

### Phase 4 : Consommation (PostgreSQL → Streamlit)

**Interface utilisateur :**
- Connexion directe à PostgreSQL (VM)
- 9 pages spécialisées d'analyse
- Visualisations interactives avec Plotly

### Phase 5 : Prédictions ML (Streamlit ↔ Flask ↔ LSTM)

**Flux de prédiction :**
1. **Déclenchement** : Utilisateur clique "🔮 Générer Prédiction"
2. **Appel API** : Streamlit → Flask (`POST /predict`)
3. **Chargement données** : Flask → PostgreSQL (VM)
4. **Prédiction** : Flask → Modèle LSTM → Résultat
5. **Recommandation** : Génération recommandation DCA
6. **Affichage** : Flask → Streamlit → Interface utilisateur

---

## 🤖 Architecture ML

### Modèle LSTM

- **Fichier** : `app/models/model.h5`
- **Type** : Réseau LSTM pour séries temporelles
- **Objectif** : Prédiction prix Bitcoin à M+30
- **Format** : TensorFlow/Keras (.h5)

### Backend Flask

**Structure :**
```
app/backend/
├── api.py                      # API REST principale
└── services/
    └── prediction_service.py   # Service de prédiction LSTM
```

**Endpoints :**
- `POST /predict` : Générer prédiction M+30
- `GET /health` : Vérification santé service
- `GET /model/status` : Statut modèle ML
- `POST /model/reload` : Recharger modèle

### Service de Prédiction

**Pipeline interne :**
1. **Chargement modèle** : Lecture `model.h5` avec TensorFlow
2. **Préparation features** : Extraction et normalisation données historiques
3. **Prédiction** : Inférence LSTM
4. **Post-traitement** : Dénormalisation et calculs dérivés
5. **Recommandation DCA** : Génération suggestions d'ajustement

---

## 🔄 Orchestration et Dépendances

### Dépendances Logiques

1. **PostgreSQL (VM)** : Doit être accessible avant tous les services
2. **Dagster UI** : Indépendant, peut démarrer sans autres services
3. **Dagster Daemon** : Dépend de Dagster UI
4. **CryptoViz App** : Indépendant de Dagster, dépend de PostgreSQL

### Health Checks

- **PostgreSQL (VM)** : `pg_isready` via réseau
- **Dagster UI** : Point GraphQL vérifié toutes les 15s
- **CryptoViz App** : Double vérification Streamlit + Flask
  - Streamlit : `http://localhost:8501/_stcore/health`
  - Flask : `http://localhost:5000/health`

### Volumes Persistants

- `db_data` : Données PostgreSQL (non utilisé, VM externe)
- `dagster_home_data` : Configuration et historique Dagster
- `ml_models` : Stockage persistant modèles ML

---

## 🔒 Sécurité et Configuration

### Gestion des Secrets

- **Fichier `.env`** : Variables sensibles (non versionné)
- **Template `.env.template`** : Modèle de configuration
- **Variables d'environnement** : Isolation des credentials

### Réseau et Accès

- **VM PostgreSQL** : Accès restreint par `pg_hba.conf`
- **Conteneurs Docker** : Réseau interne isolé
- **Ports exposés** :
  - `3000` : Dagster UI
  - `8501` : Streamlit
  - `5000` : Flask API (optionnel, debug)

### Configuration ML

- **Modèle** : Stockage sécurisé dans volume persistant
- **API** : Authentification par variables d'environnement
- **TensorFlow** : Isolation dans conteneur

---

## 🚀 Déploiement et Scalabilité

### Architecture Modulaire

- **Services découplés** : Chaque composant peut évoluer indépendamment
- **API REST** : Interface standardisée entre services
- **Conteneurisation** : Déploiement uniforme multi-environnements

### Évolutivité Horizontale

- **Base de données** : VM externe permet scale-up indépendant
- **Services métier** : Réplication possible via Docker Compose
- **API ML** : Service stateless, facilement réplicable

### Monitoring et Observabilité

- **Logs centralisés** : `docker-compose logs`
- **Health checks** : Surveillance continue des services
- **Métriques** : Dagster UI pour monitoring pipeline ETL

---

Cette architecture garantit :
- ✅ **Séparation des responsabilités** claire
- ✅ **Facilité de maintenance** avec services découplés  
- ✅ **Évolutivité** grâce à l'architecture microservices
- ✅ **Fiabilité** avec health checks et gestion d'erreurs
- ✅ **Innovation** avec intégration ML transparente