# Modèles ML

Ce répertoire contient les modèles de machine learning pour les prédictions Bitcoin.

## Fichiers

- `model.h5` : Modèle LSTM entraîné pour prédire le prix de clôture Bitcoin à M+30

## Utilisation

Le modèle est chargé par le service de prédiction dans `front_end_streamlit_app/backend/services/prediction_service.py`