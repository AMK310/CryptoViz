# CryptoViz - Projet de Test

Ce dépôt contient la configuration du tableau de bord d'analyse des données Bitcoin, actuellement en phase de test.

## Arborescence du Projet

CryptoViz_Test/
├── .env.example
├── README.md
├── docker-compose.yml
├── dagster_project/
│   ├── init.py
│   ├── assets/
│   │   ├── init.py
│   │   ├── assets_history.py
│   │   ├── assets_load.py
│   │   └── assets_price.py
│   ├── resources.py
│   └── definitions.py
├── streamlit_app/
│   ├── app.py
│   ├── requirements.txt
│   └── .streamlit/
│       └── config.toml
├── flask_api/ (Optionnel)
│   ├── app.py
│   ├── services.py
│   └── requirements.txt
└── tests/
├── test_dagster_assets.py
└── test_streamlit_data_loading.py

## Prérequis

- Docker Desktop (recommandé pour PostgreSQL et Dagster)
- Python 3.9+
- pip (gestionnaire de paquets Python)

## Configuration

1.  **Créer le fichier `.env`** :
    Copiez le contenu de `.env.example` dans un nouveau fichier nommé `.env` à la racine du projet (`CryptoViz_Test/`).
    Remplacez les valeurs d'exemple par vos identifiants PostgreSQL et toute autre clé API nécessaire.

    ```bash
    cp .env.example .env
    # Éditez .env avec vos informations
    ```

## Lancer le Projet

### Option 1: Utiliser Docker Compose (Recommandé)

1.  **Construire et lancer les services Docker :**
    Assurez-vous d'avoir Docker Desktop en cours d'exécution. Depuis la racine du projet `CryptoViz_Test/`:

    ```bash
    docker-compose up --build -d
    ```
    Ceci lancera :
    -   Un conteneur PostgreSQL (`cryptoviz_db`)
    -   Un conteneur Dagster (`dagster_daemon`)
    -   Un conteneur Dagit (`dagster_ui`)

2.  **Accéder à Dagit (UI de Dagster) :**
    Ouvrez votre navigateur à l'adresse : `http://localhost:3000`
    Dans Dagit, naviguez vers "Assets" et materialisez les assets `history_metrics` et `market_data` pour peupler votre base de données.

3.  **Lancer l'application Streamlit :**
    Depuis la racine du projet `CryptoViz_Test/`, accédez au répertoire `streamlit_app` et lancez Streamlit :

    ```bash
    cd streamlit_app
    pip install -r requirements.txt # Installez les dépendances si ce n'est pas déjà fait
    streamlit run app.py
    ```
    Ouvrez votre navigateur à l'adresse indiquée par Streamlit (généralement `http://localhost:8501`).

### Option 2: Lancer les services manuellement (sans Docker Compose pour l'application)

1.  **Lancer PostgreSQL :**
    Assurez-vous que votre instance PostgreSQL locale est en cours d'exécution et accessible (par exemple via `pg_ctl start`).

2.  **Lancer Dagster :**
    Depuis la racine du projet `CryptoViz_Test/`:

    ```bash
    pip install -e dagster_project/ # Installe les dépendances du projet Dagster
    dagit -f dagster_project/definitions.py
    ```
    Accédez à Dagit (`http://localhost:3000`) et materialisez les assets.

3.  **Lancer l'application Streamlit :**
    Depuis la racine du projet `CryptoViz_Test/`:

    ```bash
    cd streamlit_app
    pip install -r requirements.txt
    streamlit run app.py
    ```

## Développement

### Ajout de nouvelles sources de données (Dagster)
Modifiez les fichiers dans `dagster_project/assets/` et `dagster_project/resources.py` pour ajouter de nouveaux extracteurs et transformateurs de données. Pensez à mettre à jour `dagster_project/definitions.py`.

### Mise à jour de l'interface Streamlit
Modifiez `streamlit_app/app.py` pour ajouter de nouveaux indicateurs, graphiques ou fonctionnalités.

### Tests
Lancez les tests depuis la racine du projet :
```bash
pytest tests/

**3. `CryptoViz_Test/docker-compose.yml`**
(Ceci est un exemple simplifié. Vous devrez peut-être ajuster les ports ou volumes)

```yaml
version: '3.8'

services:
  cryptoviz_db:
    image: postgres:15
    container_name: cryptoviz_db
    environment:
      POSTGRES_DB: CryptoViz
      POSTGRES_USER: ${ETL_USER_POSTGRESQL}
      POSTGRES_PASSWORD: ${ETL_PSWD_POSTGRESQL}
    ports:
      - "5432:5432"
    volumes:
      - db_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $$POSTGRES_USER -d $$POSTGRES_DB"]
      interval: 5s
      timeout: 5s
      retries: 5

  dagster_ui:
    build:
      context: .
      dockerfile: ./dagster_project/Dockerfile.dagster # Créer ce Dockerfile
    container_name: dagster_ui
    command: dagster dev -f dagster_project/definitions.py -h 0.0.0.0 -p 3000 --reload-all
    environment:
      ETL_USER_POSTGRESQL: ${ETL_USER_POSTGRESQL}
      ETL_PSWD_POSTGRESQL: ${ETL_PSWD_POSTGRESQL}
    ports:
      - "3000:3000"
    volumes:
      - ./dagster_project:/opt/dagster/app/dagster_project
      - ./dagster_project/.env:/opt/dagster/app/dagster_project/.env # Mount .env
    depends_on:
      cryptoviz_db:
        condition: service_healthy

  dagster_daemon:
    build:
      context: .
      dockerfile: ./dagster_project/Dockerfile.dagster # Même Dockerfile
    container_name: dagster_daemon
    command: dagster-daemon start -f dagster_project/definitions.py
    environment:
      ETL_USER_POSTGRESQL: ${ETL_USER_POSTGRESQL}
      ETL_PSWD_POSTGRESQL: ${ETL_PSWD_POSTGRESQL}
    volumes:
      - ./dagster_project:/opt/dagster/app/dagster_project
      - ./dagster_project/.env:/opt/dagster/app/dagster_project/.env # Mount .env
    depends_on:
      cryptoviz_db:
        condition: service_healthy

volumes:
  db_data: