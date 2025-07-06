-----

Compris \! C'est une distinction cruciale. J'ai remanié la section `🔧 Services Conteneurisés (Docker Compose)` pour clairement séparer la base de données de l'ensemble conteneurisé.

Voici la version mise à jour, avec la distinction explicitement faite :

-----

# Architecture CryptoViz

🏗️ Vue d'ensemble

CryptoViz est une plateforme d'analyse de Bitcoin basée sur une architecture microservices conteneurisée avec Docker Compose, se connectant à une base de données PostgreSQL externe sur une VM.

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
                       ┌─────────────────┐    ┌─────────────────┐
                       │   Streamlit UI  │    │   Dagster UI    │
                       │ (Conteneur Docker)│◀───│ (Conteneur Docker)│
                       │                 │    │                 │
                       │ • Dashboard     │    │ • Monitoring    │
                       │ • Visualisation │    │ • Orchestration │
                       │ • Recommandations│   │ • Assets        │
                       └─────────────────┘    └─────────────────┘
```

-----

🔧 Composants de l'Architecture

L'architecture CryptoViz est composée de deux parties principales : une base de données **non conteneurisée** sur une VM externe, et un ensemble de services **conteneurisés** gérés par Docker qui s'y connectent.

### Base de Données (`cryptoviz_db`)

  - **Technologie** : **PostgreSQL 14**
  - **Déploiement** : **Non conteneurisée**, installée directement sur une Machine Virtuelle (VM) externe.
  - **Rôle** : Stockage persistant de toutes les données transformées.
  - **Port** : `5432`
  - **Réseau** : Accessible via l'**adresse IP publique de la VM**. Les conteneurs Docker (Dagster et Streamlit) s'y connectent en utilisant cette IP.

-----

### Services Conteneurisés (Docker Compose)

Ces services s'exécutent dans des conteneurs Docker et sont gérés collectivement.

#### Pipeline ETL (`dagster_ui` + `dagster_daemon`)

  * **Technologie** : Dagster
  * **Rôle** : Orchestration des pipelines.
  * **Port** : `3000` (UI)
  * **Fonctions** :
      * Extraction depuis APIs externes.
      * Transformation des données.
      * Chargement vers PostgreSQL (sur la VM).
      * Suivi et planification des runs.

#### Interface Utilisateur (`streamlit_app`)

  * **Technologie** : Streamlit.
  * **Rôle** : Tableau de bord interactif pour visualiser les données.
  * **Port** : `8501`
  * **Fonctions** :
      * Connexion à la base de données PostgreSQL
      * Visualisation des métriques.
      * Analyse technique.
      * Recommandations.

-----

📊 Flux de Données

Les données transitent en plusieurs phases, de la collecte à la consommation.

**Phase 1 : Extraction**

  * `json_mvrv` : MVRV Z-Score depuis `bitcoin-data.com`.
  * `json_unique_address` : Adresses actives depuis `Blockchain.info`.
  * `json_fear_and_greed` : Sentiment depuis `Alternative.me`.
  * `json_price_history` : Prix depuis `CoinGecko`.

**Phase 2 : Transformation**

  * `dataframe_mvrv` : Nettoyage de l'indicateur MVRV.
  * `dataframe_unique_address` : Nettoyage adresses actives uniques du BTC.
  * `dataframe_fear_and_greed` : Nettoyage des données fear and greed (sentiment de marché).
  * `dataframe_price_history` : Nettoyage prix du BTC.
  * `dataframe_history_indicator` : Jointures et agrégations.

**Phase 3 : Chargement**

Les données transformées sont chargées dans la base de données PostgreSQL sur la VM externe.

  * `market_data` : Table des données de marché lié à BTC.
  * `history_metrics` : Table des métriques historiques.

**Phase 4 : Consommation**

L'application Streamlit interroge directement la base de données PostgreSQL (sur la VM) pour la visualisation des données et la génération de recommandations.

-----

🔄 Orchestration et Dépendances

Les services Docker sont orchestrés pour assurer le bon fonctionnement de la plateforme.

  * **Dépendances Logiques** :

      * Le conteneur `dagster_ui` nécessite que le `dagster_daemon` soit démarré.
      * Les conteneurs `dagster_ui`, `dagster_daemon` et `streamlit_app` **requièrent que la base de données PostgreSQL sur la VM soit démarrée et accessible**.

  * **Bilans de santé (monitoring)** :

      * **PostgreSQL (VM)** : `pg_isready` est utilisé pour vérifier la disponibilité de la base de données sur la VM.
      * **Dagster UI** : Un point de terminaison GraphQL est vérifié toutes les 15 secondes.
      * **Streamlit** : Dépend d'une connexion réussie à la base de données PostgreSQL.

-----

🔒 Sécurité

La sécurité est prise en compte à plusieurs niveaux :

  * **Fichier `.env`** : Contient les variables sensibles et n'est pas versionné. Un modèle (`.env.template`) est fourni.
  * **Variables sensibles** : Gérées via des variables d'environnement.
  * **Connexion à la VM** : L'accès à PostgreSQL sur la VM est restreint par le fichier `pg_hba.conf`, autorisant uniquement les IP spécifiques et les utilisateurs configurés.
  * **Réseau Docker** : Les conteneurs communiquent entre eux via un réseau Docker interne.
  * **Ports exposés** : Seuls les ports essentiels pour l'accès aux interfaces (3000 pour Dagster UI, 8501 pour Streamlit) sont exposés sur la machine hôte.

Cette architecture garantit une séparation claire des responsabilités, une facilité de maintenance et une évolutivité future grâce à l'externalisation de la base de données.