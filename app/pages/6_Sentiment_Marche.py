import streamlit as st
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
data_filtered = filter_by_date(data)

st.set_page_config(layout="wide")
st.title("Sentiment du marché")

if 'Fear & Greed Index' in data_filtered.columns:
    fg_mean = data_filtered['Fear & Greed Index'].astype(float).mean()
    st.metric("Fear & Greed Index moyen (période)", f"{fg_mean:.1f} / 100")
    st.line_chart(data_filtered.set_index('Date')[['Fear & Greed Index']])

if 'Social Index' in data_filtered.columns:
    st.subheader("Social Index")
    st.line_chart(data_filtered.set_index('Date')[['Social Index']])

if 'Fear & Greed Class' in data_filtered.columns:
    st.subheader("Répartition des classes Fear & Greed")
    fg_class_counts = data_filtered['Fear & Greed Class'].value_counts()
    st.bar_chart(fg_class_counts)
    last_class = data_filtered.iloc[-1]['Fear & Greed Class']
    st.info(f"Classe Fear & Greed la plus récente : **{last_class}**") 