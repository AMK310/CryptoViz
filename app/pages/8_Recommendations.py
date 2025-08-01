import streamlit as st
import requests
import json
from datetime import datetime
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

# Configuration
FLASK_API_URL = "http://localhost:5000"  # URL de l'API Flask

engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
data_filtered = filter_by_date(data)

st.set_page_config(layout="wide")
st.title("Recommandations CryptoBot")

# Section 1: Recommandations traditionnelles basées sur les indicateurs
st.header("📊 Recommandations basées sur les indicateurs")

col1, col2 = st.columns(2)

with col1:
    st.subheader("MVRV Z-Score")
    if 'Z-Score MVRV' in data_filtered.columns:
        latest = data_filtered.iloc[-1]
        zscore = float(latest['Z-Score MVRV'])
        if zscore < 1:
            st.success("✅ Bon moment pour acheter (MVRV favorable)")
        else:
            st.info("⏳ Attendre une meilleure opportunité")
        st.metric("Z-Score MVRV actuel", f"{zscore:.2f}")

with col2:
    st.subheader("Autres indicateurs")
    # Ajoutez ici d'autres logiques basées sur vos indicateurs
    st.info("Analyse en cours...")

# Section 2: Prédictions ML avec modèle LSTM
st.header("🤖 Prédictions ML - Prix Bitcoin à M+30")

# Fonction pour appeler l'API de prédiction
def call_prediction_api():
    """Appelle l'API Flask pour obtenir une prédiction"""
    try:
        response = requests.post(
            f"{FLASK_API_URL}/predict",
            json={"use_latest_data": True},
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"Erreur API: {response.status_code}", "success": False}
    except requests.exceptions.ConnectionError:
        return {
            "error": "Impossible de se connecter à l'API de prédiction. Assurez-vous que le backend Flask est démarré.",
            "success": False
        }
    except requests.exceptions.Timeout:
        return {"error": "Timeout de l'API de prédiction", "success": False}
    except Exception as e:
        return {"error": f"Erreur inattendue: {str(e)}", "success": False}

# Interface pour les prédictions ML
col1, col2, col3 = st.columns([2, 1, 2])

with col2:
    if st.button("🔮 Générer Prédiction", type="primary", use_container_width=True):
        with st.spinner("Calcul de la prédiction en cours..."):
            prediction_result = call_prediction_api()
        
        if prediction_result.get("success", False):
            st.session_state['prediction'] = prediction_result
            st.session_state['prediction_timestamp'] = datetime.now()
        else:
            st.error(f"❌ {prediction_result.get('error', 'Erreur inconnue')}")

# Affichage des résultats de prédiction
if 'prediction' in st.session_state:
    st.success("✅ Prédiction générée avec succès!")
    
    pred = st.session_state['prediction']
    
    # Métriques principales
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        current_price = pred.get('current_price')
        if current_price:
            st.metric("Prix actuel", f"${current_price:,.2f}")
    
    with col2:
        predicted_price = pred.get('predicted_price')
        if predicted_price:
            st.metric("Prix prédit (M+30)", f"${predicted_price:,.2f}")
    
    with col3:
        price_change_percent = pred.get('price_change_percent')
        if price_change_percent is not None:
            st.metric(
                "Variation prédite", 
                f"{price_change_percent:+.1f}%",
                delta=f"{price_change_percent:+.1f}%"
            )
    
    with col4:
        confidence = pred.get('confidence', 'Inconnue')
        st.metric("Confiance", confidence)
    
    # Recommandation DCA
    st.subheader("💡 Recommandation DCA")
    dca_rec = pred.get('dca_recommendation', 'Aucune recommandation')
    
    if "Augmenter" in dca_rec:
        st.success(f"📈 {dca_rec}")
    elif "Réduire" in dca_rec:
        st.warning(f"📉 {dca_rec}")
    else:
        st.info(f"📊 {dca_rec}")
    
    # Détails techniques
    with st.expander("🔧 Détails techniques"):
        st.json(pred)
    
    # Timestamp de la prédiction
    if 'prediction_timestamp' in st.session_state:
        st.caption(f"Prédiction générée le {st.session_state['prediction_timestamp'].strftime('%d/%m/%Y à %H:%M:%S')}")

# Section d'aide
st.header("ℹ️ À propos des prédictions")
st.info("""
**Comment utiliser ces prédictions :**
- Les prédictions sont basées sur un modèle LSTM entraîné sur les données historiques
- Elles estiment le prix Bitcoin dans 30 jours pour optimiser votre stratégie DCA
- Les recommandations DCA suggèrent d'ajuster vos achats périodiques selon la tendance prédite
- ⚠️ **Important**: Ces prédictions sont des estimations et ne constituent pas des conseils financiers
""")

# Status de l'API (pour debug)
with st.expander("🔧 Status de l'API"):
    if st.button("Vérifier le status"):
        try:
            response = requests.get(f"{FLASK_API_URL}/model/status", timeout=5)
            if response.status_code == 200:
                st.json(response.json())
            else:
                st.error(f"Erreur: {response.status_code}")
        except Exception as e:
            st.error(f"Impossible de contacter l'API: {str(e)}") 