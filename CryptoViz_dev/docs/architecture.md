# Architecture du Projet CryptoBot

## 1. Introduction

Le projet CryptoBot est conçu autour d'une architecture modulaire et conteneurisée, tirant parti de Docker Compose pour orchestrer plusieurs services interdépendants. Cette approche garantit une facilité de déploiement, une isolation des composants et une scalabilité potentielle.

## 2. Vue d'Ensemble de l'Architecture

L'architecture se compose des principaux services suivants, qui collaborent pour collecter, transformer, stocker et visualiser les données du marché crypto :

* **Base de Données (PostgreSQL) :** Le cœur du stockage des données transformées.

* **Plateforme ETL (Dagster) :** Gère les pipelines d'ingestion et de transformation des données.

* **Application de Visualisation (Streamlit) :** Présente les données sous forme de tableau de bord interactif.

[Image of Architecture Diagram - À insérer ici un diagramme visuel de l'architecture]

## 3. Détail des Composants

### 3.1. Base de Données (PostgreSQL) - Service `cryptoviz_db`

* **Rôle :** Stockage persistant des données nettoyées, transformées et prêtes à l'emploi. C'est la source de vérité pour l'application Streamlit.

* **Image Docker :** `postgres:17.5-alpine3.22` (une version légère et récente).

* **Configuration :**

    * Le nom de la base de données (`CryptoViz`), l'utilisateur (`steven`) et le mot de passe sont configurés via des variables d'environnement (`.env`).

    * Les données sont persistées via un volume nommé (`db_data`) pour éviter la perte de données lors de la suppression ou la recréation des conteneurs.

* **Accès :** Les autres services Docker (Dagster, Streamlit) y accèdent via le nom de service `cryptoviz_db` sur le réseau Docker interne. L'accès externe est possible via le port `5432` mappé sur l'hôte.

### 3.2. Plateforme ETL (Dagster)

Dagster est utilisé pour définir, exécuter et monitorer les pipelines de données. Il est composé de deux services principaux :

#### 3.2.1. Interface Utilisateur Dagster (Dagit) - Service `dagster_ui`

* **Rôle :** Fournit une interface web pour visualiser les assets de données, lancer et surveiller les exécutions (runs), et inspecter les logs. C'est l'outil de gestion du pipeline ETL.

* **Image Docker :** Construite localement à partir de `Dockerfile.dagster` (situé dans `src/dagster_platform/`).

* **Accès :** Accessible via un port mappé sur l'hôte (par défaut `3000`).

* **Dépendances :** Nécessite que `cryptoviz_db` soit "healthy" avant de démarrer, garantissant que la base de données est prête.

#### 3.2.2. Démon Dagster - Service `dagster_daemon`

* **Rôle :** Exécute les processus d'arrière-plan de Dagster, tels que les planifications (schedules) pour l'exécution automatique des pipelines, les capteurs (sensors) et la coordination des exécutions en file d'attente.

* **Image Docker :** Construite localement à partir du même `Dockerfile.dagster` que `dagster_ui`.

* **Dépendances :** Nécessite que `cryptoviz_db` et `dagster_ui` soient "healthy" avant de démarrer, assurant que la base de données et l'interface Dagster sont fonctionnelles.

### 3.3. Application de Visualisation (Streamlit) - Service `streamlit_app`

* **Rôle :** Fournit l'interface utilisateur graphique sous forme de tableau de bord pour afficher les données traitées par le pipeline ETL.

* **Image Docker :** Construite localement à partir de `Dockerfile.streamlit` (situé dans `src/streamlit_app/`).

* **Accès :** Accessible via un port mappé sur l'hôte (par défaut `8501`).

* **Dépendances :** Nécessite que `cryptoviz_db` soit "healthy" et que `dagster_ui` ait démarré, garantissant que la base de données est disponible et que le pipeline est potentiellement prêt à l'emploi.

## 4. Flux de Données

Le flux de données suit un modèle ETL classique :

1.  **Extraction :** Les assets Dagster (`json_mvrv`, `json_unique_address`, `json_fear_and_greed`, `json_price_history`) effectuent des appels à diverses APIs externes pour extraire les données brutes.

2.  **Transformation :** Les assets suivants (`dataframe_mvrv`, `dataframe_unique_address`, `dataframe_fear_and_greed`, `dataframe_price_history`, `dataframe_unique_price_history`) nettoient, structurent et transforment ces données brutes en DataFrames Pandas. L'asset `dataframe_history_indicator` réalise des jointures et des agrégations supplémentaires.

3.  **Chargement :** Les assets finaux (`market_data`, `history_metrics`) chargent les DataFrames transformés dans les tables correspondantes de la base de données PostgreSQL (`cryptoviz_db`).

4.  **Consommation :** L'application Streamlit (`streamlit_app`) se connecte à la base de données PostgreSQL pour récupérer les données transformées et les visualiser sur le tableau de bord.

## 5. Gestion des Configurations et des Secrets

* Les configurations sensibles (identifiants de base de données, clés d'API) sont gérées via un fichier `.env` à la racine du projet. Ce fichier n'est **jamais** versionné.

* Un fichier `.env.template` est fourni pour documenter les variables requises.

* Docker Compose injecte ces variables d'environnement dans les conteneurs au démarrage.

Cette architecture est conçue pour être robuste, facile à développer et à maintenir, et prête pour une intégration continue/déploiement continu.