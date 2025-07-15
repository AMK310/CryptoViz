import streamlit as st
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
data_filtered = filter_by_date(data)

st.set_page_config(layout="wide")
st.title("Recommandations CryptoBot")

# Exemple de recommandation simple
if 'Z-Score MVRV' in data_filtered.columns:
    latest = data_filtered.iloc[-1]
    zscore = float(latest['Z-Score MVRV'])
    if zscore < 1:
        st.success("✅ Bon moment pour acheter (MVRV favorable)")
    else:
        st.info("⏳ Attendre une meilleure opportunité")

# Ajoute ici d'autres logiques de recommandations selon tes indicateurs 