import streamlit as st
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
data_filtered = filter_by_date(data)

st.set_page_config(layout="wide")
st.title("Indicateurs On-chain Bitcoin")

if 'Adresses actives (k)' in data_filtered.columns:
    st.subheader("Adresses actives (k)")
    st.line_chart(data_filtered.set_index('Date')[['Adresses actives (k)']])

if 'Onchain Volume' in data_filtered.columns:
    st.subheader("Volume On-chain")
    st.line_chart(data_filtered.set_index('Date')[['Onchain Volume']])

if 'Hashrate' in data_filtered.columns:
    st.subheader("Hashrate")
    st.line_chart(data_filtered.set_index('Date')[['Hashrate']])

if 'Nombre de transactions' in data_filtered.columns:
    st.subheader("Nombre de transactions")
    st.line_chart(data_filtered.set_index('Date')[['Nombre de transactions']])

if 'CME Gap Present' in data_filtered.columns:
    st.subheader("Présence d'un CME Gap")
    st.bar_chart(data_filtered.set_index('Date')[['CME Gap Present']]) 