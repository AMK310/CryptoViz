import streamlit as st
from utils.data_loader import get_db_connection, load_real_data, rename_columns
import pandas as pd

st.set_page_config(layout="wide")
st.title("Suivi de portefeuille Bitcoin")
st.info("Renseignez vos achats de Bitcoin pour suivre la valeur de votre portefeuille et simuler vos gains/pertes.")

# Saisie utilisateur
nb_achats = st.number_input("Nombre d'achats à renseigner", min_value=1, max_value=10, value=1)
portefeuille = []
for i in range(nb_achats):
    st.subheader(f"Achat #{i+1}")
    date_achat = st.date_input(f"Date d'achat #{i+1}")
    quantite = st.number_input(f"Quantité de BTC achetée #{i+1}", min_value=0.0, value=0.0, step=0.0001, format="%f")
    prix_achat = st.number_input(f"Prix d'achat unitaire (USD) #{i+1}", min_value=0.0, value=0.0, step=0.01, format="%f")
    fees = st.number_input(f"Frais (USD) #{i+1}", min_value=0.0, value=0.0, step=0.01, format="%f")
    portefeuille.append({
        'date': date_achat,
        'quantite': quantite,
        'prix_achat': prix_achat,
        'fees': fees
    })

# Récupérer le prix actuel du BTC
engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
prix_actuel = data.iloc[-1]['BTC/USD'] if 'BTC/USD' in data.columns else None
if prix_actuel is not None:
    total_btc = sum([a['quantite'] for a in portefeuille])
    total_investi = sum([a['quantite'] * a['prix_achat'] + a['fees'] for a in portefeuille])
    valeur_actuelle = total_btc * float(prix_actuel)
    gain = valeur_actuelle - total_investi
    st.metric("Valeur actuelle du portefeuille", f"{valeur_actuelle:.2f} $")
    st.metric("Gain/perte total(e)", f"{gain:.2f} $")
else:
    st.warning("Prix BTC/USD non disponible.") 