import streamlit as st
import plotly.express as px
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
data_filtered = filter_by_date(data)

st.set_page_config(layout="wide")
st.title("Indicateurs techniques Bitcoin")

# Limiter le nombre de points affichés (par exemple, 365 derniers jours)
N = 365
if len(data_filtered) > N:
    data_recent = data_filtered.tail(N)
else:
    data_recent = data_filtered

# MVRV Z-Score
if 'Z-Score MVRV' in data_recent.columns:
    st.subheader("MVRV Z-Score")
    fig = px.line(
        data_recent,
        x='Date',
        y='Z-Score MVRV',
        title="MVRV Z-Score",
        width=700,
        height=400
    )
    fig.update_traces(
        hovertemplate="Date=%{x|%d/%m/%Y}<br>Z-Score MVRV=%{y:.2f}"
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Z-Score MVRV",
        margin=dict(l=40, r=40, t=40, b=40)
    )
    fig.update_xaxes(tickformat="%b %Y", tickangle=45)
    st.plotly_chart(fig, use_container_width=True)

# MM200
if 'MM200' in data_recent.columns and 'Prix BTC ($)' in data_recent.columns:
    st.subheader("Moyenne mobile 200 jours (MM200)")
    fig = px.line(
        data_recent,
        x='Date',
        y=['Prix BTC ($)', 'MM200'],
        title="Prix BTC ($) & MM200",
        width=700,
        height=400
    )
    fig.update_traces(
        hovertemplate="Date=%{x|%d/%m/%Y}<br>Valeur=%{y:.2f}"
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Prix BTC ($)",
        margin=dict(l=40, r=40, t=40, b=40)
    )
    fig.update_xaxes(tickformat="%b %Y", tickangle=45)
    st.plotly_chart(fig, use_container_width=True)

# RSI
if 'RSI14' in data_recent.columns:
    st.subheader("RSI 14 jours")
    fig = px.line(
        data_recent,
        x='Date',
        y='RSI14',
        title="RSI 14 jours",
        width=700,
        height=400
    )
    fig.update_traces(
        hovertemplate="Date=%{x|%d/%m/%Y}<br>RSI14=%{y:.2f}"
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="RSI 14",
        margin=dict(l=40, r=40, t=40, b=40)
    )
    fig.update_xaxes(tickformat="%b %Y", tickangle=45)
    st.plotly_chart(fig, use_container_width=True)

# Volume
if 'Volume' in data_recent.columns:
    st.subheader("Volume de trading")
    fig = px.line(
        data_recent,
        x='Date',
        y='Volume',
        title="Volume de trading",
        width=700,
        height=400
    )
    fig.update_traces(
        hovertemplate="Date=%{x|%d/%m/%Y}<br>Volume=%{y:.2f}"
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Volume",
        margin=dict(l=40, r=40, t=40, b=40)
    )
    fig.update_xaxes(tickformat="%b %Y", tickangle=45)
    st.plotly_chart(fig, use_container_width=True)