import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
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
    st.subheader("📊 MVRV Z-Score")
    
    # Explication de l'indicateur
    with st.expander("💡 Qu'est-ce que le MVRV Z-Score ?", expanded=False):
        st.markdown("""
        ### 🎯 **À quoi ça sert ?**
        Le **MVRV Z-Score** est un indicateur qui mesure si Bitcoin est **sur/sous-évalué** par rapport à sa "valeur réelle".
        
        ### 🔢 **Comment ça marche ?**
        - **MVRV** = Market Value (prix actuel) ÷ Realized Value (prix moyen d'achat de tous les bitcoins)
        - **Z-Score** = Distance par rapport à la moyenne historique
        
        ### 📈 **Interprétation :**
        - 🔴 **Z-Score > 3** = Bitcoin **très cher** → Potentiel top de marché
        - 🟠 **Z-Score 2-3** = Prix **élevé** → Zone de prudence  
        - 🟡 **Z-Score 1-2** = Prix **normal à élevé**
        - 🟢 **Z-Score 0-1** = Prix **raisonnable**
        - 🟢 **Z-Score < 0** = Bitcoin **bon marché** → Opportunité d'achat
        
        ### 💡 **Utilité Pratique :**
        ✅ **Identifier les cycles** : Tops et bottoms de marché  
        ✅ **Timing d'entrée/sortie** : Éviter d'acheter trop cher  
        ✅ **Perspective long terme** : Comprendre la "juste valeur"
        """)
    
    # Graphique rainbow MVRV Z-Score
    st.subheader("📈 MVRV Z-Score - Évolution avec Zones d'Évaluation")
    
    # Préparation des données
    mvrv_data = data_recent[['Date', 'Z-Score MVRV']].copy()
    mvrv_data = mvrv_data.dropna()
    mvrv_data['Date'] = pd.to_datetime(mvrv_data['Date'])
    mvrv_data = mvrv_data.sort_values('Date')
    
    # Création du graphique rainbow
    fig = go.Figure()
    
    # Zones de background colorées
    fig.add_hrect(y0=-2, y1=0, fillcolor="green", opacity=0.2, line_width=0, annotation_text="Zone d'Achat", annotation_position="left")
    fig.add_hrect(y0=0, y1=1, fillcolor="lightgreen", opacity=0.2, line_width=0, annotation_text="Raisonnable", annotation_position="left")
    fig.add_hrect(y0=1, y1=2, fillcolor="yellow", opacity=0.2, line_width=0, annotation_text="Normal-Élevé", annotation_position="left")
    fig.add_hrect(y0=2, y1=3, fillcolor="orange", opacity=0.2, line_width=0, annotation_text="Élevé", annotation_position="left")
    fig.add_hrect(y0=3, y1=6, fillcolor="red", opacity=0.2, line_width=0, annotation_text="Très Cher", annotation_position="left")
    
    # Conversion en float et couleurs pour les points selon les valeurs
    mvrv_data['Z-Score MVRV'] = pd.to_numeric(mvrv_data['Z-Score MVRV'], errors='coerce')
    colors = []
    for value in mvrv_data['Z-Score MVRV']:
        if pd.isna(value):
            colors.append('#CCCCCC')  # Gris pour les valeurs manquantes
        elif value < 0:
            colors.append('#008000')  # Vert foncé - Zone d'achat
        elif value < 1:
            colors.append('#90EE90')  # Vert clair - Raisonnable
        elif value < 2:
            colors.append('#FFD700')  # Jaune - Normal-Élevé
        elif value < 3:
            colors.append('#FF8C00')  # Orange - Élevé
        else:
            colors.append('#FF0000')  # Rouge - Très cher
    
    # Ligne principale
    fig.add_trace(go.Scatter(
        x=mvrv_data['Date'],
        y=mvrv_data['Z-Score MVRV'],
        mode='lines+markers',
        line=dict(width=3),
        marker=dict(size=5, color=colors),
        name='MVRV Z-Score',
        hovertemplate='<b>Date:</b> %{x}<br><b>Z-Score:</b> %{y:.2f}<extra></extra>'
    ))
    
    # Configuration du graphique
    fig.update_layout(
        title={
            'text': 'MVRV Z-Score - Cycles de Sur/Sous-Évaluation',
            'x': 0.5,
            'xanchor': 'center'
        },
        xaxis_title="Date",
        yaxis_title="MVRV Z-Score",
        height=500,
        showlegend=True,
        hovermode='x unified',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(size=12)
    )
    
    # Lignes de référence importantes
    fig.add_hline(y=0, line_dash="dash", line_color="black", opacity=0.7, annotation_text="Ligne de référence (0)")
    fig.add_hline(y=3, line_dash="dash", line_color="red", opacity=0.7, annotation_text="Seuil de vente historique (3)")
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Tableau des données MVRV Z-Score
    st.subheader("📊 MVRV Z-Score - Données Complètes")
    
    # Préparation du tableau
    mvrv_table = data_filtered[['Date', 'Z-Score MVRV']].copy()
    mvrv_table = mvrv_table.dropna()
    mvrv_table['Z-Score MVRV'] = mvrv_table['Z-Score MVRV'].astype(float).round(3)
    
    # Ajout d'une colonne d'interprétation
    def get_mvrv_interpretation(value):
        try:
            value = float(value)
            if value < 0:
                return "🟢 Zone d'Achat"
            elif value < 1:
                return "🟢 Raisonnable"
            elif value < 2:
                return "🟡 Normal-Élevé"
            elif value < 3:
                return "🟠 Élevé"
            else:
                return "🔴 Très Cher"
        except (ValueError, TypeError):
            return "❓ Données manquantes"
    
    mvrv_table['Interprétation'] = mvrv_table['Z-Score MVRV'].apply(get_mvrv_interpretation)
    mvrv_table = mvrv_table.sort_values('Date', ascending=False).reset_index(drop=True)
    mvrv_table['Date'] = pd.to_datetime(mvrv_table['Date']).dt.strftime('%d/%m/%Y')
    
    # Affichage du tableau
    st.dataframe(
        mvrv_table[['Date', 'Z-Score MVRV', 'Interprétation']], 
        use_container_width=True,
        hide_index=True
    )
    
    # Métriques de synthèse
    col1, col2, col3 = st.columns(3)
    
    with col1:
        try:
            current_zscore = float(mvrv_table.iloc[0]['Z-Score MVRV'])
            st.metric(
                "Z-Score Actuel", 
                f"{current_zscore:.3f}",
                help="Valeur la plus récente du MVRV Z-Score"
            )
        except (ValueError, TypeError, IndexError):
            st.metric("Z-Score Actuel", "N/A", help="Données non disponibles")
    
    with col2:
        try:
            avg_zscore = pd.to_numeric(mvrv_table['Z-Score MVRV'], errors='coerce').mean()
            st.metric(
                "Moyenne (période)", 
                f"{avg_zscore:.3f}",
                help="Moyenne du Z-Score sur la période sélectionnée"
            )
        except (ValueError, TypeError):
            st.metric("Moyenne (période)", "N/A", help="Calcul impossible")
    
    with col3:
        try:
            current_zscore = float(mvrv_table.iloc[0]['Z-Score MVRV'])
            interpretation = get_mvrv_interpretation(current_zscore)
            st.metric(
                "État Actuel", 
                interpretation,
                help="Interprétation basée sur la valeur actuelle"
            )
        except (ValueError, TypeError, IndexError):
            st.metric("État Actuel", "❓ Inconnu", help="Données insuffisantes")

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