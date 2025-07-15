<p align="center">
  <img src="https://raw.githubusercontent.com/ton_user/cryptoViz/main/docs/banner_cryptoviz.png" alt="CryptoViz Banner" width="800"/>
</p>

<p align="center">
  <b>Plateforme complète d'analyse Bitcoin</b> — collecte de données, traitement automatisé (ETL avec Dagster), et interface utilisateur moderne avec Streamlit. Hébergement PostgreSQL externalisé via une VM pour une persistance robuste.
</p>

<p align="center">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.10-blue?logo=python"></a>
  <a href="https://dagster.io/"><img alt="Dagster" src="https://img.shields.io/badge/ETL-Dagster-3BAFDA?logo=dagster"></a>
  <a href="https://streamlit.io/"><img alt="Streamlit" src="https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit"></a>
  <a href="https://www.postgresql.org/"><img alt="PostgreSQL" src="https://img.shields.io/badge/DB-PostgreSQL-336791?logo=postgresql"></a>
  <a href="https://www.docker.com/"><img alt="Docker" src="https://img.shields.io/badge/Stack-Docker-2496ED?logo=docker"></a>
</p>

-----

# CryptoViz - Plateforme d'Analyse Bitcoin

Ce dépôt contient une plateforme complète d'analyse des données Bitcoin, comprenant un pipeline ETL avec Dagster et une interface utilisateur Streamlit. La base de données PostgreSQL est hébergée sur une machine virtuelle (VM) externe pour une meilleure scalabilité et persistance des données. **La configuration initiale de cette VM a déjà été effectuée par Steven.**

-----

## 📋 Sommaire

1.  [Prérequis](https://www.google.com/search?q=%23-pr%C3%A9requis)
2.  [Configuration de la VM PostgreSQL](https://www.google.com/search?q=%23-configuration-de-la-vm-postgresql)
3.  [Démarrage en 3 étapes](https://www.google.com/search?q=%23-d%C3%A9marrage-en-3-%C3%A9tapes)
4.  [Initialisation des données](https://www.google.com/search?q=%23-initialisation-des-donn%C3%A9es)
5.  [Commandes utiles](https://www.google.com/search?q=%23%EF%B8%8F-commandes-utiles)
6.  [Développement local](https://www.google.com/search?q=%23-d%C3%A9veloppement-local-optionnel)
7.  [Structure du projet](https://www.google.com/search?q=%23-structure-du-projet)
8.  [Dépannage](https://www.google.com/search?q=%23-d%C3%A9pannage)
9.  [Fonctionnalités](https://www.google.com/search?q=%23-fonctionnalit%C3%A9s)

-----

## Prérequis

  - **Docker Desktop** (recommandé pour l'ensemble de la stack) : [Télécharger Docker Desktop](https://www.docker.com/products/docker-desktop/)
  - **PGAdmin 4** (pour explorer la base de données sur la VM) : [Télécharger PGAdmin 4](https://www.pgadmin.org/download/)
      * *Note : Les identifiants de connexion vous seront fournis séparément.*

-----

## ☁️ Configuration de la VM PostgreSQL

**Cette partie du travail a déjà été effectuée par Steven.** La base de données PostgreSQL est installée et configurée sur la VM pour accepter les connexions depuis votre machine locale. Les utilisateurs pour ce projet (`steven`, `alexandre`, `amine`) sont créés, et les accès sont configurés dans `pg_hba.conf`.

Vous n'avez pas besoin de refaire ces étapes. Passez directement à la section de Démarrage.

-----

## 🚀 Démarrage en 3 étapes

### 1\. Configuration Locale

```bash
# Copier le template d'environnement
cp .env.template .env

# Éditer le fichier .env avec les identifiants PostgreSQL de la VM
# Utilisez l'utilisateur 'steven' pour les applications Dagster/Streamlit.
# Les valeurs nécessaires vous seront fournies séparément.
# Remplacez :
ETL_USER_POSTGRESQL=steven
ETL_PSWD_POSTGRESQL=le_mot_de_passe_de_steven_ici
ETL_POSTGRESQL_DB_HOST=IP_PUBLIQUE_DE_VOTRE_VM # L'IP publique de la VM
```

### 2\. Lancement des Services Docker

Assurez-vous d'être à la racine du projet `cryptoViz`.

```bash
# Démarrer tous les services et reconstruire les images (important après modifications)
docker-compose up --build -d
```

### 3\. Accès aux Applications

  - **Streamlit** : [http://localhost:8501](https://www.google.com/search?q=http://localhost:8501)
  - **Dagster** : [http://localhost:3000](https://www.google.com/search?q=http://localhost:3000)

-----

## 📊 Initialisation des données

1.  **Ouvrir Dagster** : [http://localhost:3000](https://www.google.com/search?q=http://localhost:3000)
2.  **Aller dans "Assets"**
3.  **Matérialiser les assets suivants dans l'ordre** (ou via un Run en sélectionnant tous les assets) :
      * `assets_load`
      * `assets_history`
      * `assets_price`
4.  Ces opérations vont extraire, transformer et charger les données dans votre base de données PostgreSQL sur la VM.
5.  **Vider le cache Streamlit** (si nécessaire, via l'icône hamburger en haut à droite de l'app Streamlit → Clear cache) pour s'assurer qu'il charge les données fraîches de la BDD.

-----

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

### Accéder à la base de données depuis votre machine locale (via PGAdmin 4)

Lancez PGAdmin 4 et configurez une nouvelle connexion de serveur avec les paramètres suivants (les détails de connexion vous seront fournis séparément) :

  * **Host/address :** L'**adresse IP PUBLIQUE de votre VM**
  * **Port :** `5432`
  * **Maintenance database :** `cryptoviz_db`
  * **Username :** `steven`, `alexandre`, ou `amine` (selon l'utilisateur que vous souhaitez utiliser)
  * **Password :** Le mot de passe associé à l'utilisateur choisi

-----

### Redémarrer complètement les services Docker (avec nettoyage des volumes)

Utile en cas de problèmes persistants ou pour un redémarrage propre.

```bash
docker-compose down -v
docker-compose up --build -d
```

-----

## 🔧 Développement local (Optionnel)

Cette option est pour développer sans Docker Compose pour la base de données. Non recommandée si vous utilisez une BDD distante.

### Option : Tout en local (y compris la BDD)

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

-----

## 📁 Structure du projet

```
CryptoViz/
├── docker-compose.yml                  # Configuration Docker Compose (si utilisé)
├── .env.template                       # Modèle pour le fichier .env
├── .env                                # Fichier de variables d'environnement (non versionné)
├── platform_dagster/                   # Pipeline ETL avec Dagster
│   ├── assets/                         # Assets Dagster (extraction/transformation)
│   │   ├── assets_history.py
│   │   ├── assets_price.py
│   │   └── assets_load.py
│   ├── resources.py                    # Ressources externes (APIs, connexions)
│   ├── definitions.py                  # Définitions Dagster (jobs, assets, schedules)
│   ├── workspace.yaml                  # Configuration workspace Dagster
│   ├── requirements.txt                # Dépendances Python Dagster
│   ├── get_latest_metrics.py           # Script de récupération/traitement des métriques
│   └── __init__.py
├── app/                                # Interface utilisateur Streamlit
│   ├── app.py                          # Application principale Streamlit
│   ├── pages/                          # Pages Streamlit (navigation)
│   │   ├── 1_Contexte_Histoire_Bitcoin.py
│   │   ├── 2_Explication_Stratégie.py
│   │   ├── 3_Indicateurs_Macroeconomiques.py
│   │   ├── 4_Indicateurs_Techniques.py
│   │   ├── 5_Indicateurs_On_Chain.py
│   │   ├── 6_Sentiment_Marche.py
│   │   ├── 7_Portefeuille.py
│   │   ├── 8_Recommendations.py
│   │   └── 9_Feedback.py
│   ├── utils/                          # Fonctions utilitaires (chargement, filtrage, etc.)
│   │   └── data_loader.py
│   ├── .streamlit/                     # Configurations spécifiques Streamlit (config.toml, etc.)
│   │   └── config.toml
│   ├── requirements.txt                # Dépendances Python Streamlit
│   └── explication.md                  # Explications techniques et documentation utilisateur
└── docs/                               # Documentation
    ├── README.md                       # Documentation du projet
    └── architecture.md                 # Architecture du projet
```

-----

## 🆘 Dépannage

### Problème de connexion à la base de données (pour Streamlit/Dagster)

1.  **Vérifiez l'état de PostgreSQL sur la VM :**
    ```bash
    # Sur la VM (accès SSH requis) :
    sudo systemctl status postgresql@14-main.service # Doit être 'active (running)'
    ```
2.  **Vérifiez la connectivité réseau depuis votre machine locale via PGAdmin :**
    Si la connexion PGAdmin échoue avec "Connection refused", le problème est sur la VM (pare-feu ou `pg_hba.conf`).
3.  **Vérifiez les logs du conteneur Docker problématique (Streamlit ou Dagster) :**
    ```bash
    docker-compose logs -f streamlit_app
    docker-compose logs -f dagster_ui
    ```
    Recherchez les messages d'erreur détaillés.

### Redémarrer complètement les services Docker (avec nettoyage des volumes)

```bash
docker-compose down -v
docker-compose up --build -d
```

-----

## 🎯 Fonctionnalités

  - **Collecte automatique** : Prix, métriques on-chain, sentiment
  - **Analyse technique** : RSI, MVRV Z-Score, moyennes mobiles
  - **Tableau de bord** : Visualisation interactive des données
  - **Recommandations** : Suggestions d'achat/vente basées sur les métriques

-----
