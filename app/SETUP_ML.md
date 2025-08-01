# 🤖 Configuration du Modèle ML pour CryptoViz

## 📁 Structure ajoutée

```
app/
├── models/                          # Répertoire pour les modèles ML
│   ├── README.md                   # Documentation des modèles
│   └── model.h5                    # Modèle LSTM (Prédiction Prix clôture BTC le mois suivant)
├── backend/                        # Backend Flask pour les prédictions
│   ├── __init__.py
│   ├── api.py                      # API Flask principale
│   └── services/
│       ├── __init__.py
│       └── prediction_service.py    # Service de prédiction LSTM
├── pages/
│   └── 8_Recommendations.py        # Page mise à jour avec bouton prédiction
├── start_backend.py                # Script de démarrage Flask
├── Dockerfile                      # Configuration Docker
└── requirements.txt                # Dépendances mises à jour
```

## 🚀 Installation et Configuration

### 1. Placer votre modèle LSTM

Placez votre fichier `model.h5` dans le répertoire `app/models/` :

```bash
cp /chemin/vers/votre/model.h5 app/models/model.h5
```

### 2. Adapter le service de prédiction

Le fichier `app/backend/services/prediction_service.py` contient une implémentation générique. Vous devez l'adapter selon :

- **Features utilisées** : Modifiez la variable `feature_columns` 
- **Séquence d'entrée** : Ajustez `sequence_length` selon votre modèle
- **Normalisation** : Remplacez la normalisation min-max par votre scaler
- **Post-processing** : Adaptez la dénormalisation du résultat

**Sections importantes à modifier :**

```python
# Line ~50: Adapter selon vos features
feature_columns = ['price', 'volume']  # Remplacer par vos vraies features

# Line ~44: Adapter selon votre modèle
sequence_length = 60  # Nombre de jours d'historique requis

# Line ~58-59: Remplacer par votre scaler sauvegardé
normalized_data = your_scaler.transform(recent_data)

# Line ~95: Adapter la dénormalisation
predicted_price = your_scaler.inverse_transform(prediction)[0][0]
```

### 3. Installation des dépendances

```bash
cd app
pip install -r requirements.txt
```

## 🔧 Utilisation

### Mode développement (local)

1. **Démarrer le backend Flask** :
```bash
cd app
python start_backend.py
```

2. **Démarrer Streamlit** (dans un autre terminal):
```bash
cd app
streamlit run app.py
```

3. **Accéder à l'application** :
   - Streamlit : http://localhost:8501
   - Backend Flask : http://localhost:5000

### Mode production (Docker)

1. **Construire et démarrer** :
```bash
docker-compose up --build cryptoviz_app
```

2. **Accéder à l'application** :
   - Streamlit : http://localhost:8501
   - Backend Flask : http://localhost:5000 (optionnel)

## 🎯 Utilisation dans Streamlit

1. Naviguez vers la page **"Recommandations CryptoBot"** (page 8)
2. Cliquez sur le bouton **"🔮 Générer Prédiction"**
3. Consultez les résultats :
   - Prix actuel vs prix prédit
   - Variation prédite en pourcentage
   - Recommandation DCA personnalisée

## 🔍 API Endpoints

Le backend Flask expose plusieurs endpoints :

- `POST /predict` : Générer une prédiction
- `GET /health` : Vérification de santé
- `GET /model/status` : Statut du modèle
- `POST /model/reload` : Recharger le modèle

### Exemple d'appel API

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"use_latest_data": true}'
```

## 🛠️ Dépannage

### Modèle non trouvé
```
Erreur: Modèle non trouvé : app/models/model.h5
```
**Solution** : Placez votre fichier `model.h5` dans `app/models/`

### TensorFlow non disponible
```
TensorFlow non disponible. Le service de prédiction ne fonctionnera pas.
```
**Solution** : Installez TensorFlow :
```bash
pip install tensorflow
# Ou pour une version plus légère :
pip install tensorflow-cpu
```

### Erreur de connexion API
```
Impossible de se connecter à l'API de prédiction
```
**Solutions** :
1. Vérifiez que Flask est démarré : http://localhost:5000/health
2. En mode Docker, utilisez le nom du service : `http://cryptoviz_app:5000`

### Erreur de features
```
Aucune colonne de features trouvée
```
**Solution** : Adaptez `feature_columns` dans `prediction_service.py` selon vos données

## 📊 Recommandations DCA

Le système génère automatiquement des recommandations d'ajustement DCA :

- **Forte baisse prédite (-10%+)** : Augmenter DCA +30%
- **Baisse modérée (-5% à -10%)** : Augmenter DCA +15%
- **Prix stable (-5% à +7%)** : Maintenir DCA habituel
- **Hausse modérée (+7% à +15%)** : Réduire DCA -10%
- **Forte hausse (+15%+)** : Réduire DCA -20%

## ⚠️ Notes importantes

1. **Adaptation nécessaire** : Le code fourni est générique et doit être adapté à votre modèle spécifique
2. **Pas de conseils financiers** : Les prédictions sont des estimations techniques
3. **Test local** : Testez toujours en local avant de déployer
4. **Sauvegarde** : Gardez une copie de votre modèle original

## 🔗 Prochaines étapes

1. Placer votre `model.h5` dans `app/models/`
2. Adapter `prediction_service.py` à votre modèle
3. Tester en local
4. Déployer avec Docker Compose