import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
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
    
    # Graphique rainbow Fear & Greed Index
    st.subheader("📈 Fear & Greed Index - Évolution avec Zones de Sentiment")
    
    # Préparation des données pour le graphique
    fg_chart_data = data_filtered[['Date', 'Fear & Greed Index']].copy()
    fg_chart_data['Fear & Greed Index'] = fg_chart_data['Fear & Greed Index'].astype(float)
    fg_chart_data = fg_chart_data.dropna()
    fg_chart_data['Date'] = pd.to_datetime(fg_chart_data['Date'])
    fg_chart_data = fg_chart_data.sort_values('Date')
    
    # Création du graphique Plotly avec zones colorées
    fig = go.Figure()
    
    # Zones de background colorées
    fig.add_hrect(y0=0, y1=20, fillcolor="red", opacity=0.2, line_width=0, annotation_text="Peur Extrême", annotation_position="left")
    fig.add_hrect(y0=20, y1=40, fillcolor="orange", opacity=0.2, line_width=0, annotation_text="Peur", annotation_position="left")
    fig.add_hrect(y0=40, y1=60, fillcolor="yellow", opacity=0.2, line_width=0, annotation_text="Neutre", annotation_position="left")
    fig.add_hrect(y0=60, y1=80, fillcolor="lightgreen", opacity=0.2, line_width=0, annotation_text="Avidité", annotation_position="left")
    fig.add_hrect(y0=80, y1=100, fillcolor="green", opacity=0.2, line_width=0, annotation_text="Avidité Extrême", annotation_position="left")
    
    # Courbe principale avec couleurs selon les valeurs
    colors = []
    for value in fg_chart_data['Fear & Greed Index']:
        if value <= 20:
            colors.append('#FF0000')  # Rouge - Peur Extrême
        elif value <= 40:
            colors.append('#FF8C00')  # Orange - Peur
        elif value <= 60:
            colors.append('#FFD700')  # Jaune - Neutre
        elif value <= 80:
            colors.append('#90EE90')  # Vert clair - Avidité
        else:
            colors.append('#008000')  # Vert foncé - Avidité Extrême
    
    # Ligne principale
    fig.add_trace(go.Scatter(
        x=fg_chart_data['Date'],
        y=fg_chart_data['Fear & Greed Index'],
        mode='lines+markers',
        line=dict(width=3),
        marker=dict(size=6, color=colors),
        name='Fear & Greed Index',
        hovertemplate='<b>Date:</b> %{x}<br><b>Index:</b> %{y:.1f}<extra></extra>'
    ))
    
    # Configuration du graphique
    fig.update_layout(
        title={
            'text': 'Fear & Greed Index - Évolution Temporelle',
            'x': 0.5,
            'xanchor': 'center'
        },
        xaxis_title="Date",
        yaxis_title="Fear & Greed Index",
        yaxis=dict(range=[0, 100], tickmode='linear', tick0=0, dtick=20),
        height=500,
        showlegend=True,
        hovermode='x unified',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(size=12)
    )
    
    # Ajout de lignes de référence
    fig.add_hline(y=20, line_dash="dash", line_color="red", opacity=0.7, annotation_text="Seuil Peur Extrême")
    fig.add_hline(y=80, line_dash="dash", line_color="green", opacity=0.7, annotation_text="Seuil Avidité Extrême")
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Tableau Fear & Greed Index avec toutes les données
    st.subheader("📊 Fear & Greed Index - Données Récentes")
    fg_data = data_filtered[['Date', 'Fear & Greed Index']].copy()
    fg_data['Fear & Greed Index'] = fg_data['Fear & Greed Index'].astype(float).round(1)
    # Prendre toutes les données et trier par date décroissante
    fg_recent = fg_data.sort_values('Date', ascending=False).reset_index(drop=True)
    
    # Ajouter des couleurs selon les niveaux
    def get_sentiment_color(value):
        if value <= 20:
            return "🔴 Peur Extrême"
        elif value <= 40:
            return "🟠 Peur"
        elif value <= 60:
            return "🟡 Neutre"
        elif value <= 80:
            return "🟢 Avidité"
        else:
            return "🔥 Avidité Extrême"
    
    fg_recent['Sentiment'] = fg_recent['Fear & Greed Index'].apply(get_sentiment_color)
    fg_recent['Date'] = pd.to_datetime(fg_recent['Date']).dt.strftime('%d/%m/%Y')
    
    st.dataframe(
        fg_recent[['Date', 'Fear & Greed Index', 'Sentiment']], 
        use_container_width=True,
        hide_index=True
    )

if 'Social Index' in data_filtered.columns:
    st.subheader("📱 Social Index - Données Récentes")
    social_data = data_filtered[['Date', 'Social Index']].copy()
    
    # Filtrer les valeurs non nulles et prendre toutes les données
    social_data = social_data.dropna(subset=['Social Index'])
    if not social_data.empty:
        social_data['Social Index'] = social_data['Social Index'].astype(float).round(2)
        social_recent = social_data.sort_values('Date', ascending=False).reset_index(drop=True)
        social_recent['Date'] = pd.to_datetime(social_recent['Date']).dt.strftime('%d/%m/%Y')
        
        st.dataframe(
            social_recent, 
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Aucune donnée Social Index disponible pour la période sélectionnée")

if 'Fear & Greed Class' in data_filtered.columns:
    st.subheader("📈 Répartition des Classes Fear & Greed")
    
    # Tableau de répartition des classes
    fg_class_counts = data_filtered['Fear & Greed Class'].value_counts()
    fg_class_df = pd.DataFrame({
        'Classe': fg_class_counts.index,
        'Nombre de jours': fg_class_counts.values,
        'Pourcentage': (fg_class_counts.values / fg_class_counts.sum() * 100).round(1)
    })
    
    # Ajouter des émojis selon les classes
    emoji_map = {
        'Extreme Fear': '🔴',
        'Fear': '🟠', 
        'Neutral': '🟡',
        'Greed': '🟢',
        'Extreme Greed': '🔥'
    }
    fg_class_df['Émoji'] = fg_class_df['Classe'].map(emoji_map).fillna('⚪')
    fg_class_df = fg_class_df[['Émoji', 'Classe', 'Nombre de jours', 'Pourcentage']]
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.dataframe(
            fg_class_df, 
            use_container_width=True,
            hide_index=True
        )
    
    with col2:
        last_class = data_filtered.iloc[-1]['Fear & Greed Class']
        last_date = data_filtered.iloc[-1]['Date']
        last_value = data_filtered.iloc[-1]['Fear & Greed Index']
        
        st.metric(
            "Classe actuelle", 
            f"{emoji_map.get(last_class, '⚪')} {last_class}",
            f"Index: {last_value}"
        )
        st.caption(f"Dernière mise à jour: {pd.to_datetime(last_date).strftime('%d/%m/%Y')}") 