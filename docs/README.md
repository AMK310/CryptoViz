<p align="center">
  <img src="https://raw.githubusercontent.com/ton_user/cryptoViz/main/docs/banner_cryptoviz.png" alt="CryptoViz Banner" width="800"/>
</p>

<p align="center">
  <b>Plateforme complète d'analyse Bitcoin avec prédictions ML</b> — collecte de données, traitement automatisé (ETL avec Dagster), prédictions LSTM via Flask API, et interface utilisateur moderne avec Streamlit. Hébergement PostgreSQL externalisé via une VM pour une persistance robuste.
</p>

<p align="center">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.10-blue?logo=python"></a>
  <a href="https://dagster.io/"><img alt="Dagster" src="https://img.shields.io/badge/ETL-Dagster-3BAFDA?logo=dagster"></a>
  <a href="https://streamlit.io/"><img alt="Streamlit" src="https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit"></a>
  <a href="https://flask.palletsprojects.com/"><img alt="Flask" src="https://img.shields.io/badge/API-Flask-000000?logo=flask"></a>
  <a href="https://www.tensorflow.org/"><img alt="TensorFlow" src="https://img.shields.io/badge/ML-TensorFlow-FF6F00?logo=tensorflow"></a>
  <a href="https://www.postgresql.org/"><img alt="PostgreSQL" src="https://img.shields.io/badge/DB-PostgreSQL-336791?logo=postgresql"></a>
  <a href="https://www.docker.com/"><img alt="Docker" src="https://img.shields.io/badge/Stack-Docker-2496ED?logo=docker"></a>
</p>

-----

# CryptoViz - Plateforme d'Analyse Bitcoin

Ce dépôt contient une plateforme complète d'analyse des données Bitcoin avec prédictions ML, comprenant un pipeline ETL avec Dagster, un backend Flask pour les prédictions LSTM, et une interface utilisateur Streamlit. La base de données PostgreSQL est hébergée sur une machine virtuelle (VM) externe pour une meilleure scalabilité et persistance des données. **La configuration initiale de cette VM a déjà été effectuée par Steven.**

-----

## 📋 Sommaire

1.  [Prérequis](https://www.google.com/search?q=%23-pr%C3%A9requis)
2.  [Configuration de la VM PostgreSQL](https://www.google.com/search?q=%23-configuration-de-la-vm-postgresql)
3.  [Démarrage en 3 étapes](https://www.google.com/search?q=%23-d%C3%A9marrage-en-3-%C3%A9tapes)
4.  [Initialisation des données](https://www.google.com/search?q=%23-initialisation-des-donn%C3%A9es)
5.  [Configuration ML et Prédictions](https://www.google.com/search?q=%23-configuration-ml-et-pr%C3%A9dictions)
6.  [Commandes utiles](https://www.google.com/search?q=%23%EF%B8%8F-commandes-utiles)
7.  [Développement local](https://www.google.com/search?q=%23-d%C3%A9veloppement-local-optionnel)
8.  [Structure du projet](https://www.google.com/search?q=%23-structure-du-projet)
9.  [Dépannage](https://www.google.com/search?q=%23-d%C3%A9pannage)
10. [Fonctionnalités](https://www.google.com/search?q=%23-fonctionnalit%C3%A9s)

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
  - **Backend Flask (API ML)** : [http://localhost:5000](https://www.google.com/search?q=http://localhost:5000) *(intégré automatiquement)*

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

## 🤖 Configuration ML et Prédictions

### Ajout de votre modèle LSTM

Pour activer les prédictions de prix Bitcoin à M+30, placez votre modèle LSTM dans le répertoire approprié :

```bash
# Placez votre fichier model.h5 dans le répertoire models
cp /chemin/vers/votre/model.h5 app/models/model.h5
```

### Adaptation du service de prédiction

Le service de prédiction doit être adapté à votre modèle spécifique. Modifiez `app/backend/services/prediction_service.py` :

- **Features utilisées** : Ligne ~50, adaptez `feature_columns` selon vos données
- **Séquence d'entrée** : Ligne ~44, ajustez `sequence_length` selon votre modèle  
- **Normalisation** : Ligne ~58, remplacez par votre scaler de normalisation
- **Post-processing** : Ligne ~95, adaptez la dénormalisation du résultat

### Utilisation des prédictions

1. Accédez à la page **"Recommandations CryptoBot"** (page 8) dans Streamlit
2. Cliquez sur le bouton **"🔮 Générer Prédiction"**
3. Consultez les résultats :
   - Prix actuel vs prix prédit à M+30
   - Variation prédite en pourcentage
   - Recommandation DCA personnalisée

### API de prédiction

Le backend Flask expose une API REST accessible à :
- `POST /predict` : Générer une prédiction
- `GET /health` : Vérification de santé
- `GET /model/status` : Statut du modèle

**Exemple d'appel API :**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"use_latest_data": true}'
```

📖 **Documentation complète** : Consultez `app/SETUP_ML.md` pour les instructions détaillées d'installation et d'adaptation.

-----

## 🛠️ Commandes utiles

### Voir les logs

```bash
# Tous les services
docker-compose logs -f

# Service spécifique
docker-compose logs -f cryptoviz_app  # Streamlit + Flask intégré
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

# Lancer le backend Flask (dans un terminal)
cd app
pip install -r requirements.txt
python start_backend.py

# Lancer Streamlit (dans un autre terminal)
cd app
streamlit run app.py
```

-----

## 📁 Structure du projet

```
cryptoViz/
├── docker-compose.yml                  # Configuration Docker Compose
├── .env.template                       # Modèle pour le fichier .env
├── .env                                # Fichier de variables d'environnement (non versionné)
├── platform_dagster/                   # Pipeline ETL avec Dagster
│   ├── assets/                         # Assets Dagster (extraction/transformation)
│   │   ├── assets_history.py           # Données historiques et métriques
│   │   ├── assets_price.py             # Données de prix et marché
│   │   └── assets_load.py              # Chargement des données
│   ├── resources.py                    # Ressources externes (APIs)
│   ├── definitions.py                  # Définitions Dagster
│   ├── workspace.yaml                  # Configuration workspace Dagster
│   ├── requirements.txt                # Dépendances Python Dagster
│   └── Dockerfile.dagster              # Image Docker Dagster
├── app/                                # Application Streamlit + Backend Flask
│   ├── app.py                          # Application Streamlit principale
│   ├── start_backend.py                # Script de démarrage Flask
│   ├── Dockerfile                      # Image Docker unifiée (Streamlit + Flask)
│   ├── requirements.txt                # Dépendances Python (Streamlit + Flask + TensorFlow)
│   ├── models/                         # 🤖 Modèles ML
│   │   ├── README.md                   # Documentation des modèles
│   │   └── model.h5                    # Modèle LSTM (à ajouter)
│   ├── backend/                        # 🔧 Backend Flask pour prédictions ML
│   │   ├── api.py                      # API Flask principale
│   │   └── services/
│   │       └── prediction_service.py   # Service de prédiction LSTM
│   ├── pages/                          # Pages Streamlit
│   │   ├── 1_Contexte_Histoire_Bitcoin.py
│   │   ├── 2_Explication_Stratégie.py
│   │   ├── 3_Indicateurs_Macroeconomiques.py
│   │   ├── 4_Indicateurs_Techniques.py
│   │   ├── 5_Indicateurs_On_Chain.py
│   │   ├── 6_Sentiment_Marche.py
│   │   ├── 7_Portefeuille.py
│   │   ├── 8_Recommendations.py        # 🔮 Page avec prédictions ML
│   │   └── 9_Feedback.py
│   ├── utils/                          # Utilitaires Streamlit
│   ├── .streamlit/                     # Configuration Streamlit
│   └── SETUP_ML.md                     # 📖 Guide configuration ML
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

### Problèmes liés aux prédictions ML

**Modèle non trouvé :**
```
Erreur: Modèle non trouvé : app/models/model.h5
```
**Solution :** Placez votre fichier `model.h5` dans `app/models/`

**Backend Flask inaccessible :**
```
Impossible de se connecter à l'API de prédiction
```
**Solutions :**
1. Vérifiez les logs : `docker-compose logs -f cryptoviz_app`
2. Testez l'API : `curl http://localhost:5000/health`
3. Redémarrez le service : `docker-compose restart cryptoviz_app`

**TensorFlow non disponible :**
```
TensorFlow non disponible. Le service de prédiction ne fonctionnera pas.
```
**Solution :** Vérifiez l'installation dans le conteneur ou installez localement :
```bash
pip install tensorflow
```

-----

## 🎯 Fonctionnalités

### 📊 Analyse de données
  - **Collecte automatique** : Prix, métriques on-chain, sentiment via APIs
  - **Analyse technique** : RSI, MVRV Z-Score, moyennes mobiles
  - **Tableau de bord interactif** : Visualisation temps réel des données Bitcoin
  - **Interface moderne** : 9 pages spécialisées avec navigation intuitive

### 🤖 Prédictions ML
  - **Modèle LSTM** : Prédiction prix Bitcoin à M+30
  - **API REST Flask** : Service de prédiction intégré
  - **Recommandations DCA** : Suggestions d'ajustement des achats périodiques
  - **Interface utilisateur** : Bouton de prédiction dans la page Recommandations

### 🔧 Infrastructure
  - **Pipeline ETL automatisé** : Dagster pour l'orchestration des données
  - **Base PostgreSQL externalisée** : Stockage robuste sur VM
  - **Architecture microservices** : Services conteneurisés avec Docker
  - **Configuration flexible** : Variables d'environnement et volumes persistants

-----