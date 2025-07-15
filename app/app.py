import streamlit as st
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date
import pandas as pd

engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)

# Titre dynamique
st.set_page_config(layout="wide")
st.title("CryptoBot - Test Démo")

data_filtered = filter_by_date(data)
if data_filtered.empty:
    st.warning("Aucune donnée pour la période sélectionnée.")
    st.stop()

# -----------------------
# UI
# -----------------------

# Affichage dynamique de toutes les colonnes sous forme de tableau
st.subheader("Aperçu des données filtrées")
st.dataframe(data_filtered)

# Résumé synthétique
date_label = f"(au {data_filtered['Date'].max().date()})"
st.header(f"📈 Résumé de la tendance actuelle {date_label}")
latest = data_filtered.iloc[-1]
st.metric("Cours BTC/USD", f"{latest['Prix BTC ($)']:.0f} $")
st.line_chart(data_filtered.set_index('Date')[['Prix BTC ($)']])
st.metric("MVRV Z-Score", f"{float(latest['Z-Score MVRV']):.2f}")
st.metric("Fear & Greed", f"{latest['Fear & Greed Index']} / 100")

# Logique d'analyse simple
zscore = float(latest['Z-Score MVRV'])
if zscore < 1:
    st.success("✅ Bon moment pour acheter (MVRV favorable)")
else:
    st.info("⏳ Attendre une meilleure opportunité")