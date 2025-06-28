# Projet CryptoBot : Tableau de Bord Décisionnel et Pipeline ETL

## Table des Matières

1.  [Introduction](#1-introduction)
2.  [Fonctionnalités](#2-fonctionnalités)
3.  [Architecture](#3-architecture)
4.  [Prérequis](#4-prérequis)
5.  [Démarrage Rapide](#5-démarrage-rapide)
6.  [Variables d'Environnement](#6-variables-denvironnement)
7.  [Structure du Projet](#7-structure-du-projet)
8.  [Développement et Ajout de Fonctionnalités](#8-développement-et-ajout-de-fonctionnalités)
9.  [Dépannage (FAQ)](#9-dépannage-faq)
10. [Contribution](#10-contribution)
11. [Licence](#11-licence)

---

## 1. Introduction

Ce projet `CryptoBot` est une solution complète pour la collecte, la transformation et l'analyse de données de marché et on-chain du Bitcoin. Il utilise **Dagster** pour l'orchestration des pipelines ETL et **Streamlit** pour la visualisation des données via un tableau de bord décisionnel interactif.

L'objectif est de fournir des indicateurs clés pour l'analyse des tendances du marché crypto et d'aider à la prise de décision.

## 2. Fonctionnalités

* **Collecte de données :** Récupération automatique de données historiques des prix, des adresses actives, du MVRV Z-Score et du Fear & Greed Index via diverses APIs (CoinGecko, Alternative.me, Blockchain.info, bitcoin-data.com).
* **Transformation ETL :** Traitement, nettoyage et agrégation des données brutes à l'aide de Dagster.
* **Base de données PostgreSQL :** Stockage persistant des données transformées.
* **Tableau de bord Streamlit :** Visualisation interactive des indicateurs techniques et on-chain, résumé de tendance et logique d'analyse simple.
* **Simulation de stratégie :** Section dédiée pour le développement futur de stratégies de trading (intégration Power BI prévue).

## 3. Architecture

Le projet est composé de plusieurs services orchestrés par Docker Compose :

* **`cryptoviz_db` (PostgreSQL):** Base de données relationnelle pour stocker les données traitées.
* **`dagster_ui` (Dagit):** Interface utilisateur de Dagster pour visualiser et gérer les pipelines ETL.
* **`dagster_daemon`:** Processus d'arrière-plan de Dagster pour l'exécution des planifications et capteurs.
* **`streamlit_app`:** Application web Streamlit servant le tableau de bord décisionnel.

[Image of Architecture Diagram - À insérer ici si vous avez un diagramme]

## 4. Prérequis

Avant de démarrer le projet, assurez-vous d'avoir les éléments suivants installés sur votre machine :

* **Docker Desktop** (inclut Docker Engine et Docker Compose) : [Lien de téléchargement Docker](https://www.docker.com/products/docker-desktop/)
* Un éditeur de texte (VS Code, Sublime Text, etc.).

## 5. Démarrage Rapide

Suivez ces étapes pour démarrer l'ensemble du projet :

1.  **Cloner le dépôt Git :**
    ```bash
    git clone <URL_DE_VOTRE_DEPOT_GITHUB>
    cd <NOM_DE_VOTRE_DOSSIER_PROJET>
    ```

2.  **Créer le fichier `.env` :**
    Copiez le fichier `.env.template` et renommez la copie en `.env`.
    ```bash
    cp .env.template .env
    ```
    Ouvrez le fichier `.env` et remplissez les variables d'environnement avec vos valeurs.

3.  **Démarrer les services Docker Compose :**
    Utilisez les scripts de démarrage pour une expérience simplifiée.
    ```bash
    ./scripts/start.sh
    ```
    *Si `scripts/start.sh` n'est pas exécutable, exécutez `chmod +x scripts/*.sh` d'abord.*

    Alternativement (commande manuelle) :
    ```bash
    docker compose up --build -d
    ```
    (`-d` pour démarrer en mode détaché)

4.  **Accéder aux applications :**
    Une fois que tous les services sont démarrés (cela peut prendre quelques minutes au premier lancement), vous pouvez accéder aux interfaces :
    * **Tableau de bord Streamlit :** `http://localhost:8501`
    * **Interface utilisateur Dagster (Dagit) :** `http://localhost:3000`

5.  **Initialiser les données (via Dagster UI) :**
    * Accédez à l'interface Dagit (`http://localhost:3000`).
    * Allez dans l'onglet "Assets".
    * Sélectionnez tous les assets (`assets_load`, `assets_history`, `assets_price`) et cliquez sur "Materialize selected". Cela déclenchera la collecte des données et l'insertion dans la base de données. Vous devrez peut-être lancer cette matérialisation plusieurs fois si les dépendances ne sont pas toutes à jour.
    * **Important :** Après la matérialisation, assurez-vous de vider le cache de Streamlit (bouton de menu en haut à droite > "Clear cache" ou "Clear cache and rerun") pour forcer le rechargement des données.

## 6. Variables d'Environnement

Le fichier `.env` à la racine du projet contient les configurations sensibles et les paramètres de connexion.
**NE COMMITEZ JAMAIS VOTRE FICHIER `.env` REMPLI SUR GIT !**

Variables requises dans `.env` :

```ini
# Variables pour la base de données PostgreSQL
ETL_USER_POSTGRESQL=<votre_utilisateur_postgresql>
ETL_PSWD_POSTGRESQL=<votre_mot_de_passe_postgresql>
ETL_POSTGRESQL_DB_HOST=cryptoviz_db # Nom du service Docker pour la DB
ETL_POSTGRESQL_DB_PORT=5432
ETL_POSTGRESQL_DB_NAME=CryptoViz # Nom de la base de données

# Ports exposés sur l'hôte
HOST_PORT_STREAMLIT=8501
HOST_PORT_DAGSTER_UI=3000

# Variables supplémentaires pour les ressources Dagster (si nécessaire)
# Par exemple, pour les ressources des APIs (voir resources.py)
# MVRV_API_START_DAY=YYYY-MM-DD
# MVRV_API_END_DAY=YYYY-MM-DD
# UNIQUE_ADDRESS_START_DAY=YYYY-MM-DD
# UNIQUE_ADDRESS_TIMESPAN=1year
# FEAR_GREED_NUMBER_DAY=365