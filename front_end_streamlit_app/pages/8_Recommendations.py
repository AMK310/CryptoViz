import streamlit as st
import requests
import json
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

# Configuration
FLASK_API_URL = "http://bitcoin-api:5001"  # URL de l'API Flask (nom du service Docker)

# Fonction pour récupérer les données Bitcoin via Yahoo Finance
@st.cache_data(ttl=300)  # Cache pendant 5 minutes
def get_bitcoin_data():
    """Récupère les données Bitcoin récentes via Yahoo Finance"""
    try:
        btc = yf.Ticker("BTC-USD")
        # Récupérer les 30 derniers jours
        data = btc.history(period="30d", interval="1d")
        
        if data.empty:
            return None
        
        # Calcul d'indicateurs simples
        data['MM_7'] = data['Close'].rolling(window=7).mean()
        data['MM_20'] = data['Close'].rolling(window=20).mean()
        data['RSI'] = calculate_rsi(data['Close'])
        
        return data
    except Exception as e:
        st.error(f"Erreur lors de la récupération des données: {e}")
        return None

def calculate_rsi(prices, window=14):
    """Calcule le RSI (Relative Strength Index)"""
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

st.set_page_config(layout="wide")
st.title("Recommandations CryptoBot")

# Récupération des données Bitcoin
data = get_bitcoin_data()

# Section 1: Recommandations traditionnelles basées sur les indicateurs
st.header("📊 Recommandations basées sur les indicateurs")

if data is not None:
    latest_data = data.iloc[-1]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Analyse technique")
        
        # Prix actuel vs moyennes mobiles
        current_price = latest_data['Close']
        mm_7 = latest_data['MM_7']
        mm_20 = latest_data['MM_20']
        
        st.metric("Prix actuel", f"${current_price:,.2f}")
        
        if current_price > mm_20:
            st.success("✅ Prix au-dessus de la MM20 - Tendance haussière")
        else:
            st.warning("⚠️ Prix en-dessous de la MM20 - Prudence")
        
        # Affichage des moyennes mobiles
        col_mm1, col_mm2 = st.columns(2)
        with col_mm1:
            st.metric("MM7", f"${mm_7:.2f}")
        with col_mm2:
            st.metric("MM20", f"${mm_20:.2f}")
    
    with col2:
        st.subheader("🔄 RSI (Force Relative)")
        
        rsi_current = latest_data['RSI']
        if not pd.isna(rsi_current):
            st.metric("RSI (14j)", f"{rsi_current:.1f}")
            
            if rsi_current < 30:
                st.success("✅ RSI < 30 - Zone de survente, possible achat")
            elif rsi_current > 70:
                st.warning("⚠️ RSI > 70 - Zone de surachat, prudence")
            else:
                st.info("📊 RSI neutre (30-70)")
        else:
            st.info("RSI en cours de calcul...")
            
        # Variation sur 7 jours
        if len(data) >= 7:
            price_7d_ago = data.iloc[-7]['Close']
            variation_7d = ((current_price - price_7d_ago) / price_7d_ago) * 100
            st.metric("Variation 7j", f"{variation_7d:+.1f}%")
else:
    st.error("❌ Impossible de récupérer les données Bitcoin")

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
    
    # Prix actuel et indicateurs Yahoo Finance
    st.subheader("📊 Prix et Indicateurs Techniques (Yahoo Finance)")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        current_price = pred.get('data', {}).get('current_price')
        if current_price:
            st.metric("Prix actuel", f"${current_price:,.2f}")
    
    with col2:
        indicators = pred.get('data', {}).get('indicators', {})
        mm200 = indicators.get('mm200')
        if mm200:
            st.metric("MM200", f"${mm200:,.2f}")
        else:
            st.metric("MM200", "N/A")
    
    with col3:
        rsi14 = indicators.get('rsi14')
        if rsi14:
            st.metric("RSI14", f"{rsi14:.1f}")
        else:
            st.metric("RSI14", "N/A")
    
    # Prédictions à différents horizons
    st.subheader("🔮 Prédictions ML à Différents Horizons")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        predicted_price_1d = pred.get('data', {}).get('predicted_price_1d')
        variation_1d = pred.get('data', {}).get('variation_1d')
        if predicted_price_1d:
            st.metric(
                "Prix prédit (J+1)", 
                f"${predicted_price_1d:,.2f}",
                delta=f"{variation_1d:+.1f}%" if variation_1d is not None else None
            )
        else:
            st.metric("Prix prédit (J+1)", "N/A")
    
    with col2:
        predicted_price_7d = pred.get('data', {}).get('predicted_price_7d')
        variation_7d = pred.get('data', {}).get('variation_7d')
        if predicted_price_7d:
            st.metric(
                "Prix prédit (J+7)", 
                f"${predicted_price_7d:,.2f}",
                delta=f"{variation_7d:+.1f}%" if variation_7d is not None else None
            )
        else:
            st.metric("Prix prédit (J+7)", "N/A")
    
    with col3:
        predicted_price_30d = pred.get('data', {}).get('predicted_price_30d')
        variation_30d = pred.get('data', {}).get('variation_percent')
        if predicted_price_30d:
            st.metric(
                "Prix prédit (J+30)", 
                f"${predicted_price_30d:,.2f}",
                delta=f"{variation_30d:+.1f}%" if variation_30d is not None else None
            )
        else:
            st.metric("Prix prédit (J+30)", "N/A")
    
    with col4:
        confidence = pred.get('data', {}).get('confidence_score')
        if confidence:
            st.metric("Confiance", f"{confidence:.2f}")
        else:
            st.metric("Confiance", "N/A")
    
    # Recommandation DCA
    st.subheader("💡 Recommandation DCA")
    dca_rec = pred.get('data', {}).get('dca_recommendation', {})
    
    if dca_rec:
        action = dca_rec.get('action', '')
        message = dca_rec.get('message', 'Aucune recommandation')
        reason = dca_rec.get('reason', '')
        
        if action == "increase":
            st.success(f"📈 {message}")
        elif action == "reduce":
            st.warning(f"📉 {message}")
        else:
            st.info(f"📊 {message}")
        
        if reason:
            st.caption(f"💡 {reason}")
    else:
        st.info("📊 Aucune recommandation DCA disponible")
    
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