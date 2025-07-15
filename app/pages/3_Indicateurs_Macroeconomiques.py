import streamlit as st
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
data_filtered = filter_by_date(data)

st.set_page_config(layout="wide")
st.title("Indicateurs macroéconomiques")

if 'CPI (%)' in data_filtered.columns:
    st.subheader("Indice des prix à la consommation (CPI)")
    st.line_chart(data_filtered.set_index('Date')[['CPI (%)']])

if 'M2' in data_filtered.columns:
    st.subheader("Masse monétaire M2")
    st.line_chart(data_filtered.set_index('Date')[['M2']])

if 'Taux d\'intérêt' in data_filtered.columns:
    st.subheader("Taux d'intérêt")
    st.line_chart(data_filtered.set_index('Date')[["Taux d'intérêt"]])

if 'Inflation' in data_filtered.columns:
    st.subheader("Inflation")
    st.line_chart(data_filtered.set_index('Date')[['Inflation']]) 