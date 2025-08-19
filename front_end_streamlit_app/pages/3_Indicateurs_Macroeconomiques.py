import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import requests
import io
from datetime import datetime, timedelta
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

# Configuration de la page
st.set_page_config(layout="wide", page_title="Indicateurs Macroéconomiques", page_icon="🌍")

# Configuration API Alpha Vantage
API_KEY = "7D61EJFT6DZC67BO"  # Clé API Alpha Vantage
BASE_URL = "https://www.alphavantage.co/query"

# Fonctions utilitaires
@st.cache_data(ttl=3600)  # Cache de 1 heure
def fetch_alpha_vantage_data(function_name, interval="monthly"):
    """Récupère les données depuis Alpha Vantage"""
    try:
        url = f'{BASE_URL}?function={function_name}&interval={interval}&apikey={API_KEY}&datatype=csv'
        response = requests.get(url)
        
        if response.status_code == 200:
            df = pd.read_csv(io.StringIO(response.text))
            if 'timestamp' in df.columns and 'value' in df.columns:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                df = df.sort_values('timestamp')
                df['value'] = pd.to_numeric(df['value'], errors='coerce')
                return df
        return None
    except Exception as e:
        st.error(f"Erreur lors de la récupération des données {function_name}: {e}")
        return None

def create_inflation_zones_chart(df, title, y_column, zones_config):
    """Crée un graphique avec zones d'inflation colorées"""
    fig = go.Figure()
    
    # Données principales
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df[y_column],
        mode='lines',
        name=title,
        line=dict(color='#1f77b4', width=3),
        hovertemplate='<b>%{x}</b><br>' +
                     f'{title}: %{{y:.2f}}%<br>' +
                     '<extra></extra>'
    ))
    
    # Zones d'inflation
    for zone in zones_config:
        fig.add_hline(
            y=zone['value'], 
            line_dash="dash", 
            line_color=zone['color'],
            annotation_text=zone['label'],
            annotation_position="bottom right"
        )
        
        # Zone de fond colorée
        if 'fill_below' in zone:
            fig.add_hrect(
                y0=zone['fill_below'],
                y1=zone['value'],
                fillcolor=zone['color'],
                opacity=0.1,
                layer="below",
                line_width=0
            )
    
    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title="Pourcentage (%)",
        hovermode='x unified',
        height=500
    )
    
    return fig

# Titre principal
st.title("🌍 Indicateurs Macroéconomiques américains")

st.markdown("""
## 📊 Impact des Conditions Économiques américaines sur Bitcoin

Les **indicateurs macroéconomiques américains** influencent directement Bitcoin car :
- Les **États-Unis** dominent l'économie mondiale et les marchés financiers
- Le **Dollar américain (USD)** est la devise de référence mondiale
- La **politique monétaire de la Fed** affecte la liquidité globale
- Bitcoin est souvent perçu comme une **réserve de valeur** alternative face à l'inflation

Ces métriques nous aident à comprendre l'environnement économique dans lequel évolue Bitcoin.
""")

# Récupération des données
st.markdown("---")
st.header("📈 Données Économiques en Temps Réel")

with st.spinner("📡 Récupération des données Alpha Vantage..."):
    # 1. Federal Funds Rate (Taux directeur de la Fed)
    fed_funds_data = fetch_alpha_vantage_data("FEDERAL_FUNDS_RATE")
    
    # 2. Consumer Price Index (Indice des prix à la consommation)
    cpi_data = fetch_alpha_vantage_data("CPI")
    
    # 3. Global Commodities Index (Indice global des matières premières)
    commodities_data = fetch_alpha_vantage_data("ALL_COMMODITIES")

# Section 1: Taux directeur de la Fed (Federal Funds Rate)
if fed_funds_data is not None and not fed_funds_data.empty:
    st.markdown("---")
    st.header("🏦 Taux Directeur de la Fed (Federal Funds Rate)")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Configuration des zones pour les taux d'intérêt
        interest_zones = [
            {'value': 0.5, 'color': 'green', 'label': 'Très Accommodant (<0.5%)', 'fill_below': 0},
            {'value': 2.0, 'color': 'yellow', 'label': 'Accommodant (0.5-2%)', 'fill_below': 0.5},
            {'value': 4.0, 'color': 'orange', 'label': 'Neutre (2-4%)', 'fill_below': 2.0},
            {'value': 6.0, 'color': 'red', 'label': 'Restrictif (>4%)', 'fill_below': 4.0}
        ]
        
        fig_fed = create_inflation_zones_chart(
            fed_funds_data, 
            "Taux Directeur de la Fed", 
            "value", 
            interest_zones
        )
        st.plotly_chart(fig_fed, use_container_width=True)
    
    with col2:
        # Métriques actuelles
        current_rate = fed_funds_data['value'].iloc[-1]
        prev_rate = fed_funds_data['value'].iloc[-2] if len(fed_funds_data) > 1 else current_rate
        rate_change = current_rate - prev_rate
        
        st.metric(
            "Taux Actuel",
            f"{current_rate:.2f}%",
            delta=f"{rate_change:+.2f}%"
        )
        
        # Moyenne sur 12 mois
        avg_12m = fed_funds_data['value'].tail(12).mean()
        st.metric(
            "Moyenne 12 mois",
            f"{avg_12m:.2f}%"
        )
        
        # Maximum historique (5 dernières années)
        max_5y = fed_funds_data['value'].tail(60).max()
        st.metric(
            "Max 5 ans",
            f"{max_5y:.2f}%"
        )
    
    # Explication de l'indicateur
    with st.expander("💡 **Impact du Taux Directeur sur Bitcoin**", expanded=False):
        st.markdown("""
        ### 🏦 Qu'est-ce que le Federal Funds Rate ?
        Le **taux directeur de la Fed** est le taux d'intérêt auquel les banques se prêtent de l'argent entre elles. 
        C'est l'outil principal de la politique monétaire américaine.
        
        ### 📊 Zones d'Interprétation
        - **🟢 Très Accommodant (0-0.5%)** : Liquidité maximale, favorable aux actifs risqués
        - **🟡 Accommodant (0.5-2%)** : Politique expansive, soutien à la croissance
        - **🟠 Neutre (2-4%)** : Équilibre entre croissance et inflation
        - **🔴 Restrictif (>4%)** : Lutte contre l'inflation, frein à la spéculation
        
        ### ₿ Relation avec Bitcoin
        - **Taux bas** → Plus de liquidité → Recherche de rendement → **Bitcoin attractive**
        - **Taux élevés** → Moins de liquidité → Fuite vers actifs "sûrs" → **Pression sur Bitcoin**
        - Les **annonces de la Fed** créent souvent de la volatilité sur Bitcoin
        - Bitcoin peut servir de **couverture contre les politiques monétaires expansives**
        """)
    
    # Table téléchargeable
    st.subheader("📋 Données Historiques du Taux Directeur")
    display_fed = fed_funds_data.copy()
    display_fed['Date'] = display_fed['timestamp'].dt.strftime('%Y-%m')
    display_fed['Taux (%)'] = display_fed['value']
    
    # Ajouter une colonne d'interprétation
    display_fed['Politique Monétaire'] = display_fed['value'].apply(
        lambda x: "🟢 Très Accommodante" if x <= 0.5
                 else "🟡 Accommodante" if x <= 2.0
                 else "🟠 Neutre" if x <= 4.0
                 else "🔴 Restrictive"
    )
    
    st.dataframe(
        display_fed[['Date', 'Taux (%)', 'Politique Monétaire']].tail(24),
        use_container_width=True,
        hide_index=True
    )

# Section 2: Consumer Price Index (CPI)
if cpi_data is not None and not cpi_data.empty:
    st.markdown("---")
    st.header("📊 Indice des Prix à la Consommation (CPI)")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Configuration des zones pour l'inflation
        inflation_zones = [
            {'value': 2.0, 'color': 'green', 'label': 'Cible Fed (2%)', 'fill_below': 0},
            {'value': 3.0, 'color': 'yellow', 'label': 'Modérée (2-3%)', 'fill_below': 2.0},
            {'value': 5.0, 'color': 'orange', 'label': 'Élevée (3-5%)', 'fill_below': 3.0},
            {'value': 10.0, 'color': 'red', 'label': 'Très Élevée (>5%)', 'fill_below': 5.0}
        ]
        
        # Calcul du taux d'inflation YoY (Year over Year)
        cpi_data_calc = cpi_data.copy()
        cpi_data_calc['inflation_yoy'] = cpi_data_calc['value'].pct_change(periods=12) * 100
        
        fig_cpi = go.Figure()
        
        # Ligne principale d'inflation YoY
        fig_cpi.add_trace(go.Scatter(
            x=cpi_data_calc['timestamp'],
            y=cpi_data_calc['inflation_yoy'],
            mode='lines',
            name='Inflation YoY',
            line=dict(color='#ff7f0e', width=3),
            hovertemplate='<b>%{x}</b><br>' +
                         'Inflation: %{y:.2f}%<br>' +
                         '<extra></extra>'
        ))
        
        # Zones d'inflation
        for zone in inflation_zones:
            fig_cpi.add_hline(
                y=zone['value'], 
                line_dash="dash", 
                line_color=zone['color'],
                annotation_text=zone['label'],
                annotation_position="bottom right"
            )
            
            if 'fill_below' in zone:
                fig_cpi.add_hrect(
                    y0=zone['fill_below'],
                    y1=zone['value'],
                    fillcolor=zone['color'],
                    opacity=0.1,
                    layer="below",
                    line_width=0
                )
        
        fig_cpi.update_layout(
            title="Inflation américaine (Variation YoY du CPI)",
            xaxis_title="Date",
            yaxis_title="Inflation (%)",
            hovermode='x unified',
            height=500
        )
        
        st.plotly_chart(fig_cpi, use_container_width=True)
    
    with col2:
        # Métriques actuelles
        if not cpi_data_calc['inflation_yoy'].dropna().empty:
            current_inflation = cpi_data_calc['inflation_yoy'].dropna().iloc[-1]
            prev_inflation = cpi_data_calc['inflation_yoy'].dropna().iloc[-2] if len(cpi_data_calc['inflation_yoy'].dropna()) > 1 else current_inflation
            inflation_change = current_inflation - prev_inflation
            
            st.metric(
                "Inflation Actuelle",
                f"{current_inflation:.2f}%",
                delta=f"{inflation_change:+.2f}%"
            )
            
            # Écart à la cible Fed
            fed_target = 2.0
            deviation = current_inflation - fed_target
            st.metric(
                "Écart Cible Fed",
                f"{deviation:+.2f}%",
                help="Différence avec l'objectif de 2% de la Fed"
            )
            
            # Moyenne 6 mois
            avg_6m = cpi_data_calc['inflation_yoy'].dropna().tail(6).mean()
            st.metric(
                "Moyenne 6 mois",
                f"{avg_6m:.2f}%"
            )
    
    # Explication de l'indicateur
    with st.expander("💡 **Impact de l'Inflation sur Bitcoin**", expanded=False):
        st.markdown("""
        ### 📈 Qu'est-ce que le CPI ?
        Le **Consumer Price Index** mesure l'évolution des prix des biens et services achetés par les consommateurs. 
        Il s'agit de l'indicateur principal d'inflation aux États-Unis.
        
        ### 🎯 Cible de la Fed
        La **Réserve Fédérale** vise une inflation de **2% par an**, considérée comme optimale pour l'économie.
        
        ### 📊 Zones d'Inflation
        - **🟢 Cible (≤2%)** : Inflation maîtrisée, environnement stable
        - **🟡 Modérée (2-3%)** : Légèrement au-dessus de la cible
        - **🟠 Élevée (3-5%)** : Préoccupation, intervention probable de la Fed
        - **🔴 Très Élevée (>5%)** : Crise inflationniste, politiques restrictives
        
        ### ₿ Relation avec Bitcoin
        - **Inflation élevée** → Dévaluation du dollar → **Bitcoin comme réserve de valeur**
        - **Bitcoin = "Digital Gold"** face à l'inflation monétaire
        - Les **pics d'inflation** coïncident souvent avec l'adoption institutionnelle
        - **Corrélation positive** historique entre inflation et performance de Bitcoin
        """)
    
    # Table téléchargeable
    st.subheader("📋 Données Historiques de l'Inflation")
    display_cpi = cpi_data_calc.dropna(subset=['inflation_yoy']).copy()
    display_cpi['Date'] = display_cpi['timestamp'].dt.strftime('%Y-%m')
    display_cpi['Inflation YoY (%)'] = display_cpi['inflation_yoy'].round(2)
    
    # Ajouter une colonne d'interprétation
    display_cpi['État Inflation'] = display_cpi['inflation_yoy'].apply(
        lambda x: "🟢 Cible" if x <= 2.0
                 else "🟡 Modérée" if x <= 3.0
                 else "🟠 Élevée" if x <= 5.0
                 else "🔴 Très Élevée"
    )
    
    st.dataframe(
        display_cpi[['Date', 'Inflation YoY (%)', 'État Inflation']].tail(24),
        use_container_width=True,
        hide_index=True
    )

# Section 3: Global Commodities Index
if commodities_data is not None and not commodities_data.empty:
    st.markdown("---")
    st.header("🛢️ Indice Global des Matières Premières")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Calcul de la variation YoY pour les commodités
        commodities_calc = commodities_data.copy()
        commodities_calc['variation_yoy'] = commodities_calc['value'].pct_change(periods=12) * 100
        
        fig_commodities = go.Figure()
        
        # Graphique de l'indice des commodités
        fig_commodities.add_trace(go.Scatter(
            x=commodities_calc['timestamp'],
            y=commodities_calc['value'],
            mode='lines',
            name='Indice Commodités',
            line=dict(color='#2ca02c', width=3),
            hovertemplate='<b>%{x}</b><br>' +
                         'Indice: %{y:.2f}<br>' +
                         '<extra></extra>'
        ))
        
        # Ligne de tendance moyenne mobile 12 mois
        commodities_calc['ma_12'] = commodities_calc['value'].rolling(window=12).mean()
        fig_commodities.add_trace(go.Scatter(
            x=commodities_calc['timestamp'],
            y=commodities_calc['ma_12'],
            mode='lines',
            name='Moyenne Mobile 12M',
            line=dict(color='orange', width=2, dash='dash'),
            hovertemplate='<b>%{x}</b><br>' +
                         'MM12: %{y:.2f}<br>' +
                         '<extra></extra>'
        ))
        
        fig_commodities.update_layout(
            title="Indice Global des Matières Premières",
            xaxis_title="Date",
            yaxis_title="Indice",
            hovermode='x unified',
            height=500
        )
        
        st.plotly_chart(fig_commodities, use_container_width=True)
    
    with col2:
        # Métriques actuelles
        current_index = commodities_data['value'].iloc[-1]
        prev_index = commodities_data['value'].iloc[-2] if len(commodities_data) > 1 else current_index
        index_change = ((current_index - prev_index) / prev_index) * 100
        
        st.metric(
            "Indice Actuel",
            f"{current_index:.2f}",
            delta=f"{index_change:+.2f}%"
        )
        
        # Variation YoY
        if not commodities_calc['variation_yoy'].dropna().empty:
            yoy_change = commodities_calc['variation_yoy'].dropna().iloc[-1]
            st.metric(
                "Variation Annuelle",
                f"{yoy_change:+.2f}%"
            )
        
        # Position vs moyenne historique
        historical_avg = commodities_data['value'].mean()
        vs_avg = ((current_index - historical_avg) / historical_avg) * 100
        st.metric(
            "vs Moyenne Historique",
            f"{vs_avg:+.2f}%"
        )
    
    # Explication de l'indicateur
    with st.expander("💡 **Impact des Matières Premières sur Bitcoin**", expanded=False):
        st.markdown("""
        ### 🌍 Qu'est-ce que l'Indice Global des Commodités ?
        Cet indice mesure les prix d'un panier diversifié de **matières premières** incluant :
        - Énergie (pétrole, gaz naturel)
        - Métaux précieux (or, argent)
        - Métaux industriels (cuivre, aluminium)
        - Produits agricoles (blé, maïs, café)
        
        ### 📊 Signification Économique
        - **Indicateur d'inflation** : Hausse des commodités → pression inflationniste
        - **Cycle économique** : Reflète la demande mondiale et la croissance
        - **Géopolitique** : Sensible aux tensions et disruptions d'approvisionnement
        
        ### ₿ Relation avec Bitcoin
        - **Corrélation positive** : Bitcoin et commodités montent ensemble en période d'inflation
        - **Alternative digitale** à l'or et aux matières premières physiques
        - **Hedge contre l'inflation** : Les deux bénéficient de la dépréciation monétaire
        - **Diversification** : Bitcoin complète un portefeuille de commodités
        - **Crisis alpha** : Performance supérieure de Bitcoin lors de crises des commodités
        """)

# Section de synthèse
st.markdown("---")
st.header("🎯 Synthèse Macroéconomique")

if all([fed_funds_data is not None, cpi_data is not None, commodities_data is not None]):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("🏦 Environnement Monétaire")
        current_fed_rate = fed_funds_data['value'].iloc[-1]
        
        if current_fed_rate <= 0.5:
            env_status = "🟢 Très Accommodant"
            btc_impact = "Très Favorable"
        elif current_fed_rate <= 2.0:
            env_status = "🟡 Accommodant"
            btc_impact = "Favorable"
        elif current_fed_rate <= 4.0:
            env_status = "🟠 Neutre"
            btc_impact = "Neutre"
        else:
            env_status = "🔴 Restrictif"
            btc_impact = "Défavorable"
        
        st.markdown(f"""
        **Status** : {env_status}
        **Taux Fed** : {current_fed_rate:.2f}%
        **Impact BTC** : {btc_impact}
        """)
    
    with col2:
        st.subheader("📊 Pression Inflationniste")
        # Récupération de l'inflation actuelle
        if not cpi_data.empty and len(cpi_data) >= 12:
            current_cpi = cpi_data['value'].iloc[-1]
            year_ago_cpi = cpi_data['value'].iloc[-13]
            current_inflation = ((current_cpi - year_ago_cpi) / year_ago_cpi) * 100
            
            if current_inflation <= 2.0:
                inflation_status = "🟢 Maîtrisée"
                btc_narrative = "Store of Value"
            elif current_inflation <= 3.0:
                inflation_status = "🟡 Modérée"
                btc_narrative = "Hedge Potentiel"
            elif current_inflation <= 5.0:
                inflation_status = "🟠 Élevée"
                btc_narrative = "Hedge Actif"
            else:
                inflation_status = "🔴 Très Élevée"
                btc_narrative = "Refuge Essentiel"
            
            st.markdown(f"""
            **Status** : {inflation_status}
            **Inflation** : {current_inflation:.2f}%
            **Narratif BTC** : {btc_narrative}
            """)
    
    with col3:
        st.subheader("🛢️ Cycle des Commodités")
        current_commodities = commodities_data['value'].iloc[-1]
        commodities_avg = commodities_data['value'].tail(24).mean()
        
        if current_commodities > commodities_avg * 1.1:
            commodity_status = "🔴 Cycle Haussier"
            correlation = "Positive"
        elif current_commodities > commodities_avg * 0.9:
            commodity_status = "🟡 Stabilité"
            correlation = "Neutre"
        else:
            commodity_status = "🟢 Cycle Baissier"
            correlation = "Découplage"
        
        st.markdown(f"""
        **Status** : {commodity_status}
        **Indice** : {current_commodities:.2f}
        **Corrélation BTC** : {correlation}
        """)

# Conclusion et recommandations
st.subheader("💡 Implications pour Bitcoin")

st.markdown("""
### 🎯 **Analyse Confluente**

L'analyse combinée de ces trois indicateurs révèle l'environnement macroéconomique dans lequel évolue Bitcoin :

**🏦 Politique Monétaire** + **📊 Inflation** + **🛢️ Commodités** = **₿ Contexte Bitcoin**

### 📈 **Scénarios Types**

1. **🟢 Environnement Pro-Bitcoin** :
   - Taux Fed bas + Inflation modérée + Commodités en hausse
   - Liquidité abondante + Recherche de rendement + Hedge inflation

2. **🟡 Environnement Neutre** :
   - Taux Fed neutres + Inflation cible + Commodités stables
   - Évaluation sur les fondamentaux + Adoption technologique

3. **🔴 Environnement Défavorable** :
   - Taux Fed élevés + Déflation + Commodités en baisse
   - Fuite vers USD + Risk-off généralisé + Liquidité rare

### 🎯 **Utilisation Stratégique**

- **DCA Timing** : Environnement défavorable = Opportunité d'accumulation
- **Risk Management** : Ajuster l'exposition selon le contexte macro
- **Narrative Tracking** : Suivre l'évolution du narratif "Digital Gold"
""")

# Données pour export
if st.button("📥 Exporter Toutes les Données Macro"):
    # Création d'un DataFrame combiné
    combined_data = pd.DataFrame()
    
    if fed_funds_data is not None:
        fed_export = fed_funds_data[['timestamp', 'value']].copy()
        fed_export.columns = ['Date', 'Federal_Funds_Rate']
        combined_data = fed_export
    
    if cpi_data is not None:
        cpi_export = cpi_data[['timestamp', 'value']].copy()
        cpi_export.columns = ['Date', 'CPI_Index']
        if not combined_data.empty:
            combined_data = pd.merge(combined_data, cpi_export, on='Date', how='outer')
        else:
            combined_data = cpi_export
    
    if commodities_data is not None:
        commodities_export = commodities_data[['timestamp', 'value']].copy()
        commodities_export.columns = ['Date', 'Commodities_Index']
        if not combined_data.empty:
            combined_data = pd.merge(combined_data, commodities_export, on='Date', how='outer')
        else:
            combined_data = commodities_export
    
    if not combined_data.empty:
        combined_data = combined_data.sort_values('Date')
        csv = combined_data.to_csv(index=False)
        st.download_button(
            label="💾 Télécharger CSV Complet",
            data=csv,
            file_name=f"indicateurs_macro_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )

# Footer avec sources
st.markdown("---")
st.markdown("""
### 📝 Sources et Méthodologie

- **Données** : [Alpha Vantage Economic Indicators API](https://www.alphavantage.co/documentation/#economic-indicators)
- **Federal Funds Rate** : Réserve Fédérale américaine
- **CPI** : Bureau of Labor Statistics (BLS)
- **Global Commodities** : Indices composite de matières premières
- **Fréquence** : Données mensuelles, mises à jour automatiquement
- **Cache** : Données mises en cache 1 heure pour optimiser les performances

⚠️ **Avertissement** : Ces indicateurs sont fournis à des fins d'analyse. 
Ils ne constituent pas des conseils en investissement. Bitcoin reste un actif très volatil.
""")

# CSS pour améliorer l'apparence
st.markdown("""
<style>
.metric-card {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #1f77b4;
    margin: 0.5rem 0;
}
</style>
""", unsafe_allow_html=True)
