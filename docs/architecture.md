# 🏗️ Architecture CryptoViz - Documentation Technique

## 📋 Table des Matières

1. [Vue d'ensemble](#️-vue-densemble)
2. [Architecture Microservices](#-architecture-microservices)
3. [Services Docker](#-services-docker)
4. [Flux de Données](#-flux-de-données)
5. [API et Intégrations](#-api-et-intégrations)
6. [Modèle de Données](#️-modèle-de-données)
7. [Orchestration](#-orchestration)
8. [Sécurité](#-sécurité)
9. [Monitoring](#-monitoring)
10. [Évolutivité](#-évolutivité)

## 🏗️ Vue d'ensemble

CryptoViz implémente une **architecture microservices moderne** basée sur Docker Compose, combinant collecte automatisée de données, machine learning, et interface utilisateur interactive.

### 🎯 Principes Architecturaux

- **Séparation des responsabilités** : Chaque service a un rôle défini
- **Faible couplage** : Services indépendants communicant via API
- **Haute cohésion** : Fonctionnalités regroupées logiquement
- **Containerisation** : Déploiement reproductible et isolation
- **Observabilité** : Logs, health checks, et monitoring intégrés

### 📊 Diagramme d'Architecture

```mermaid
graph TB
    %% Sources de données externes
    subgraph "🌐 APIs Externes"
        CG[CoinGecko API]
        AM[Alternative.me API]
        BI[Blockchain.info API]
        YF[Yahoo Finance API]
    end

    %% Couche ETL
    subgraph "🔄 Couche ETL"
        DU[Dagster UI<br/>:3000]
        DD[Dagster Daemon<br/>Background]
    end

    %% Couche de données
    subgraph "🗄️ Couche Données"
        PG[(PostgreSQL<br/>:5432)]
        PGA[pgAdmin4<br/>:5050]
    end

    %% Couche ML/API
    subgraph "🤖 Couche ML"
        API[Flask API<br/>:5001]
        MODEL[LSTM Model<br/>bitcoin_lstm_model.h5]
    end

    %% Couche présentation
    subgraph "🖥️ Couche Présentation"
        ST[Streamlit UI<br/>:8501]
        P1[Page Contexte]
        P2[Page Stratégie DCA]
        P3[Page Macro]
        P4[Page Technique]
        P5[Page On-Chain]
        P6[Page Sentiment]
        P7[Page Portefeuille]
        P8[Page Recommandations]
        P9[Page Feedback]
    end

    %% Connexions
    CG --> DU
    AM --> DU
    BI --> DU
    YF --> API
    DU --> PG
    DD --> PG
    PG --> PGA
    PG --> ST
    API --> MODEL
    ST --> API
    ST --> P1
    ST --> P2
    ST --> P3
    ST --> P4
    ST --> P5
    ST --> P6
    ST --> P7
    ST --> P8
    ST --> P9
```

## 🔧 Architecture Microservices

### 🏭 Services Principaux

| Service | Responsabilité | Technologie | Port |
|---------|---------------|-------------|------|
| **cryptoviz_db** | Persistance des données | PostgreSQL 17.5 | 5432 |
| **pgadmin** | Administration DB | pgAdmin4 | 5050 |
| **dagster_ui** | Interface ETL | Dagster WebUI | 3000 |
| **dagster_daemon** | Orchestration ETL | Dagster Daemon | - |
| **bitcoin-api** | Prédictions ML | Flask + TensorFlow | 5001 |
| **streamlit_app** | Interface utilisateur | Streamlit | 8501 |

### 🌐 Réseaux Docker

```yaml
networks:
  default:              # Réseau par défaut (DB, Dagster, Streamlit)
  bitcoin-network:      # Réseau ML (API Flask + Streamlit)
```

## 🔧 Services Docker

### 1. 🗄️ Base de Données (`cryptoviz_db`)

```yaml
services:
  cryptoviz_db:
    image: postgres:17.5-alpine3.22
    environment:
      POSTGRES_DB: CryptoViz
      POSTGRES_USER: ${ETL_USER_POSTGRESQL}
      POSTGRES_PASSWORD: ${ETL_PSWD_POSTGRESQL}
    ports:
      - "${ETL_POSTGRESQL_DB_PORT}:5432"
    volumes:
      - db_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $$POSTGRES_USER -d $$POSTGRES_DB"]
      interval: 5s
      timeout: 5s
      retries: 3
```

**Caractéristiques :**
- **Volume persistant** : `db_data` pour conservation des données
- **Health check** : Vérification automatique de disponibilité
- **Accès externe** : Port configuré via variables d'environnement
- **Optimisations Alpine** : Image légère et sécurisée

### 2. 🛠️ Administration DB (`pgadmin`)

```yaml
services:
  pgadmin:
    image: dpage/pgadmin4:latest
    environment:
      PGADMIN_DEFAULT_EMAIL: ${PGADMIN_DEFAULT_EMAIL}
      PGADMIN_DEFAULT_PASSWORD: ${PGADMIN_DEFAULT_PASSWORD}
      PGADMIN_CONFIG_SERVER_MODE: 'False'
    ports:
      - "${HOST_PORT_PGADMIN}:80"
    volumes:
      - pgadmin_data:/var/lib/pgadmin
      - ./pgadmin_servers.json:/pgadmin4/servers.json:ro
```

**Fonctionnalités :**
- **Configuration automatique** : Serveur PostgreSQL pré-configuré
- **Mode desktop** : Pas d'authentification supplémentaire
- **Persistance** : Données pgAdmin sauvegardées
- **Accès sécurisé** : Identifiants configurables

### 3. 🔄 Pipeline ETL (`dagster_ui` + `dagster_daemon`)

```yaml
services:
  dagster_ui:
    build:
      context: .
      dockerfile: ./platform_dagster/Dockerfile
    ports:
      - "3000:3000"
    environment:
      DAGSTER_POSTGRES_USER: ${ETL_USER_POSTGRESQL}
      DAGSTER_POSTGRES_PASSWORD: ${ETL_PSWD_POSTGRESQL}
      DAGSTER_POSTGRES_DB: ${ETL_POSTGRESQL_DB_NAME}
      DAGSTER_POSTGRES_HOSTNAME: cryptoviz_db
    depends_on:
      cryptoviz_db:
        condition: service_healthy

  dagster_daemon:
    build:
      context: .
      dockerfile: ./platform_dagster/Dockerfile
    command: ["dagster-daemon", "run"]
    environment:
      DAGSTER_POSTGRES_USER: ${ETL_USER_POSTGRESQL}
      DAGSTER_POSTGRES_PASSWORD: ${ETL_PSWD_POSTGRESQL}
      DAGSTER_POSTGRES_DB: ${ETL_POSTGRESQL_DB_NAME}
      DAGSTER_POSTGRES_HOSTNAME: cryptoviz_db
    depends_on:
      dagster_ui:
        condition: service_healthy
```

**Architecture ETL :**
- **UI séparée** : Interface web pour monitoring
- **Daemon background** : Exécution automatique des jobs
- **Configuration centralisée** : Variables d'environnement partagées
- **Dépendances ordonnées** : Démarrage séquentiel garanti

### 4. 🤖 API Machine Learning (`bitcoin-api`)

```yaml
services:
  bitcoin-api:
    build:
      context: .
      dockerfile: backend/Dockerfile
    ports:
      - "5001:5001"
    volumes:
      - ./models:/app/models
    environment:
      FLASK_APP: backend.api
      FLASK_ENV: production
    restart: unless-stopped
    networks:
      - bitcoin-network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5001/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

**Caractéristiques ML :**
- **Modèles persistants** : Volume pour modèles TensorFlow
- **API REST** : Endpoints standardisés
- **Health monitoring** : Surveillance continue
- **Réseau dédié** : Communication avec Streamlit

### 5. 🖥️ Interface Utilisateur (`streamlit_app`)

```yaml
services:
  streamlit_app:
    build:
      context: .
      dockerfile: ./front_end_streamlit_app/Dockerfile
    ports:
      - "8501:8501"
    environment:
      ETL_POSTGRESQL_DB_HOST: cryptoviz_db
      ETL_USER_POSTGRESQL: ${ETL_USER_POSTGRESQL}
      ETL_PSWD_POSTGRESQL: ${ETL_PSWD_POSTGRESQL}
      ETL_POSTGRESQL_DB_NAME: ${ETL_POSTGRESQL_DB_NAME}
    networks:
      - default
      - bitcoin-network
    depends_on:
      cryptoviz_db:
        condition: service_healthy
```

**Fonctionnalités :**
- **Multi-réseau** : Accès DB et API ML
- **Configuration dynamique** : Variables d'environnement
- **Pages multiples** : 9 pages spécialisées
- **Cache intégré** : Performance optimisée

## 📊 Flux de Données

### 🔄 Pipeline ETL Complet

```mermaid
sequenceDiagram
    participant APIs as 🌐 APIs Externes
    participant Dagster as 🔄 Dagster ETL
    participant DB as 🗄️ PostgreSQL
    participant ML as 🤖 Flask API
    participant UI as 🖥️ Streamlit

    %% Phase 1: Extraction
    APIs->>Dagster: 1. Collecte données temps réel
    Note over APIs,Dagster: CoinGecko, Alternative.me,<br/>Blockchain.info

    %% Phase 2: Transformation
    Dagster->>Dagster: 2. Nettoyage et transformation
    Note over Dagster: Calculs indicateurs,<br/>Agrégations temporelles

    %% Phase 3: Chargement
    Dagster->>DB: 3. Stockage données transformées
    Note over DB: Tables: market_data,<br/>history_metrics

    %% Phase 4: Prédictions ML
    ML->>APIs: 4a. Récupération données fraîches (Yahoo Finance)
    ML->>ML: 4b. Génération prédictions LSTM
    Note over ML: Prédictions J+1, J+7, J+30<br/>+ Recommandations DCA

    %% Phase 5: Visualisation
    UI->>DB: 5a. Requêtes données historiques
    UI->>ML: 5b. Requêtes prédictions
    UI->>UI: 5c. Génération visualisations
    Note over UI: 9 pages spécialisées<br/>Graphiques interactifs
```

### 📈 Assets Dagster - Détail

#### Phase 1 : Extraction (Assets JSON)
```python
# Sources de données
@asset
def json_mvrv() -> dict:
    """Extraction MVRV Z-Score depuis bitcoin-data.com"""
    
@asset  
def json_fear_and_greed() -> dict:
    """Extraction Fear & Greed Index depuis Alternative.me"""
    
@asset
def json_price_history() -> dict:
    """Extraction prix historiques depuis CoinGecko"""
    
@asset
def json_unique_address() -> dict:
    """Extraction adresses actives depuis Blockchain.info"""
```

#### Phase 2 : Transformation (Assets DataFrame)
```python
# Nettoyage et transformation
@asset
def dataframe_mvrv(json_mvrv: dict) -> pd.DataFrame:
    """Transformation et nettoyage données MVRV"""
    
@asset
def dataframe_history_indicator(...) -> pd.DataFrame:
    """Jointures et calculs d'indicateurs techniques"""
```

#### Phase 3 : Chargement (Assets Tables)
```python
# Persistance en base
@asset
def market_data(dataframe_history_indicator: pd.DataFrame):
    """Chargement table principale market_data"""
    
@asset
def history_metrics(dataframe_history_indicator: pd.DataFrame):
    """Chargement métriques historiques"""
```

## 🔗 API et Intégrations

### 🌐 APIs Externes Utilisées

| API | Endpoint | Données | Fréquence |
|-----|----------|---------|-----------|
| **CoinGecko** | `/coins/bitcoin/market_chart` | Prix, volume, market cap | Quotidienne |
| **Alternative.me** | `/fng/` | Fear & Greed Index | Quotidienne |
| **Blockchain.info** | `/charts/n-unique-addresses` | Adresses actives | Quotidienne |
| **Yahoo Finance** | `yfinance.download('BTC-USD')` | Prix temps réel, MM200, RSI14 | Temps réel |

### 🤖 API ML Interne (Flask)

#### Endpoints Disponibles

```python
# Health check
GET /health
Response: {"status": "healthy", "timestamp": "..."}

# Prédictions Bitcoin
GET /predict
Response: {
    "current_price": 95000.0,
    "predicted_price_1d": 96500.0,
    "predicted_price_7d": 98200.0, 
    "predicted_price_30d": 105000.0,
    "variation_1d": 1.58,
    "variation_7d": 3.37,
    "variation_30d": 10.53,
    "confidence_score": 0.85,
    "indicators": {
        "mm200": 92000.0,
        "rsi14": 68.5
    },
    "dca_recommendation": {
        "action": "buy",
        "intensity": "normal",
        "reasoning": "Prix sous MM200, RSI neutre"
    }
}
```

#### Architecture ML Service

```python
class BitcoinPredictionService:
    def __init__(self):
        self.model = load_model('models/bitcoin_lstm_model.h5')
        
    def get_latest_bitcoin_data(self) -> pd.DataFrame:
        """Récupération données fraîches Yahoo Finance"""
        
    def predict_rolling_days(self, data: pd.DataFrame, days: int) -> list:
        """Prédictions multi-horizons avec variations réalistes"""
        
    def generate_dca_recommendation(self, current_price: float, mm200: float, rsi14: float) -> dict:
        """Génération recommandations DCA basées sur indicateurs"""
```

## 🗄️ Modèle de Données

### 📊 Tables PostgreSQL

#### Table `market_data`
```sql
CREATE TABLE market_data (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    price DECIMAL(15,2),
    market_cap BIGINT,
    volume_24h BIGINT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

#### Table `history_metrics`
```sql
CREATE TABLE history_metrics (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    mvrv_zscore DECIMAL(10,4),
    fear_greed_index INTEGER,
    unique_addresses INTEGER,
    rsi_14 DECIMAL(10,4),
    ma_200 DECIMAL(15,2),
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 🔄 Relations et Index

```sql
-- Index pour performance
CREATE INDEX idx_market_data_date ON market_data(date);
CREATE INDEX idx_history_metrics_date ON history_metrics(date);

-- Contraintes d'intégrité
ALTER TABLE market_data ADD CONSTRAINT unique_date UNIQUE(date);
ALTER TABLE history_metrics ADD CONSTRAINT unique_date_metrics UNIQUE(date);
```

## 🔄 Orchestration

### 🐳 Dépendances Docker Compose

```mermaid
graph TD
    A[cryptoviz_db] --> B[pgadmin]
    A --> C[dagster_ui] 
    C --> D[dagster_daemon]
    A --> E[streamlit_app]
    F[bitcoin-api] -.-> E
    
    A -.->|health check| C
    C -.->|health check| D
    A -.->|health check| E
```

### ⚕️ Health Checks Détaillés

| Service | Test | Intervalle | Timeout | Retries |
|---------|------|------------|---------|---------|
| **PostgreSQL** | `pg_isready` | 5s | 5s | 3 |
| **Dagster UI** | GraphQL `/server_info` | 15s | 10s | 5 |
| **Flask API** | `curl /health` | 30s | 10s | 3 |

### 🔧 Configuration d'Environnement

```bash
# Base de données
ETL_POSTGRESQL_DB_HOST=cryptoviz_db
ETL_POSTGRESQL_DB_PORT=5432
ETL_POSTGRESQL_DB_NAME=CryptoViz
ETL_USER_POSTGRESQL=cryptoviz_user
ETL_PSWD_POSTGRESQL=secure_password

# pgAdmin4
HOST_PORT_PGADMIN=5050
PGADMIN_DEFAULT_EMAIL=admin@admin.com
PGADMIN_DEFAULT_PASSWORD=admin_password

# API ML
FLASK_APP=backend.api
FLASK_ENV=production
```

## 🔒 Sécurité

### 🛡️ Mesures de Sécurité Implémentées

#### 1. **Isolation des Services**
- **Réseaux Docker séparés** : Isolation logique des communications
- **Ports minimaux exposés** : Seuls les ports nécessaires sont ouverts
- **Conteneurs read-only** : Système de fichiers en lecture seule quand possible

#### 2. **Gestion des Secrets**
- **Variables d'environnement** : Pas de mots de passe hardcodés
- **Fichier .env exclu** : `.gitignore` empêche le versioning
- **Template fourni** : `env.txt` avec exemples de configuration

#### 3. **Accès Base de Données**
- **Utilisateur dédié** : Pas d'utilisation du superuser postgres
- **Permissions limitées** : Accès restreint aux tables nécessaires
- **Connexions SSL** : Chiffrement des communications (configurables)

#### 4. **API Security**
- **CORS configuré** : Origines autorisées spécifiquement
- **Rate limiting** : Protection contre les abus (implémentable)
- **Input validation** : Validation des données d'entrée

### 🔐 Bonnes Pratiques Recommandées

```bash
# Générer des mots de passe forts
openssl rand -base64 32

# Rotation des secrets
# Modifier .env et redémarrer les services

# Backup sécurisé
docker exec cryptoviz_db pg_dump -U $USER --no-password $DB > backup_$(date +%Y%m%d).sql
```

## 📊 Monitoring

### 📈 Métriques Collectées

#### 1. **Métriques Système**
```bash
# CPU et mémoire par service
docker stats --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}"

# Espace disque volumes
docker system df
```

#### 2. **Métriques Applicatives**
- **Dagster Assets** : Succès/échec des matérialisations
- **API Response Time** : Latence des prédictions ML
- **DB Connections** : Nombre de connexions actives
- **Streamlit Sessions** : Utilisateurs connectés

#### 3. **Logs Centralisés**
```bash
# Collecte logs par service
docker-compose logs -f --tail=100 service_name

# Export logs pour analyse
docker-compose logs --since=24h > logs_$(date +%Y%m%d).txt
```

### 🚨 Alerting (Extensible)

```yaml
# Exemple configuration Prometheus (à implémenter)
alerting:
  rules:
    - alert: ServiceDown
      expr: up{job="cryptoviz"} == 0
      for: 5m
      
    - alert: HighMemoryUsage  
      expr: container_memory_usage_bytes / container_memory_limit_bytes > 0.8
      for: 10m
```

## 🚀 Évolutivité

### 📈 Scalabilité Horizontale

#### 1. **Réplication de Services**
```yaml
# Exemple scale Streamlit
services:
  streamlit_app:
    deploy:
      replicas: 3
    # Load balancer nécessaire
```

#### 2. **Base de Données**
- **Read Replicas** : PostgreSQL avec réplication maître-esclave
- **Connection Pooling** : PgBouncer pour optimiser les connexions
- **Sharding** : Partitionnement par période temporelle

#### 3. **Cache Layer**
```yaml
# Ajout Redis pour cache
services:
  redis:
    image: redis:alpine
    ports:
      - "6379:6379"
```

### 🔧 Optimisations Performance

#### 1. **Base de Données**
```sql
-- Partitionnement temporel
CREATE TABLE market_data_2024 PARTITION OF market_data
FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');

-- Index composites
CREATE INDEX idx_market_date_price ON market_data(date, price);
```

#### 2. **Application**
- **Streamlit Cache** : `@st.cache_data` pour fonctions coûteuses
- **Batch Processing** : Traitement par lots dans Dagster
- **Async Operations** : API Flask avec async/await

#### 3. **Infrastruture**
```yaml
# Ressources dédiées
services:
  streamlit_app:
    deploy:
      resources:
        limits:
          memory: 512M
          cpus: '1'
        reservations:
          memory: 256M
          cpus: '0.5'
```

### 🔄 Migration et Déploiement

#### 1. **Stratégies de Déploiement**
- **Blue-Green** : Déploiement sans interruption
- **Rolling Updates** : Mise à jour progressive des services
- **Canary Releases** : Tests sur subset d'utilisateurs

#### 2. **Backup et Recovery**
```bash
# Backup automatisé
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
docker exec cryptoviz_db pg_dump -U $USER $DB > backup_$DATE.sql
aws s3 cp backup_$DATE.sql s3://cryptoviz-backups/
```

#### 3. **Monitoring de Déploiement**
- **Health Checks** : Vérification post-déploiement
- **Rollback automatique** : En cas d'échec des health checks
- **Notifications** : Slack/Email pour statut déploiement

---

## 🎯 **Architecture - Points Clés**

### ✅ **Forces de l'Architecture**
- **Modularité** : Services indépendants et spécialisés
- **Observabilité** : Logs, métriques, et health checks intégrés
- **Reproductibilité** : Docker garantit la consistance
- **Évolutivité** : Architecture préparée pour la montée en charge
- **Sécurité** : Isolation et bonnes pratiques implémentées

### 🔄 **Améliorations Futures**
- **Kubernetes** : Orchestration plus avancée
- **Message Queue** : RabbitMQ/Kafka pour communications asynchrones
- **Monitoring avancé** : Prometheus + Grafana
- **CI/CD** : GitLab CI ou GitHub Actions
- **Tests automatisés** : Unit tests et tests d'intégration

Cette architecture moderne et robuste fournit une base solide pour le développement et la maintenance de CryptoViz. 🏗️