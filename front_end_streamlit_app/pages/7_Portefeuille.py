import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import requests
from utils.data_loader import get_db_connection, load_real_data, rename_columns
import json

@st.cache_data(ttl=600)
def load_real_data(_engine):
    if _engine is None:
        st.error("❌ La connexion à la base de données a échoué. Impossible de charger les données.")
        return pd.DataFrame()

    try:
        query = """
        SELECT
            hm.date,
            md.price_usd,
            md.market_cap,
            hm.active_addresses,
            hm.fear_greed_index,
            hm.fear_greed_classification,
            hm.mvrv_z_score
        FROM
            history_metrics hm
        JOIN
            market_data md ON hm.date = md.date
        ORDER BY
            hm.date ASC;
        """

        df = pd.read_sql(query, _engine)
        df['date'] = pd.to_datetime(df['date'])

        # --- NOUVELLE LOGIQUE DE CONVERSION DE TYPE ---
        # Convertir 'mvrv_z_score' et 'fear_greed_index' en numérique, gérant les erreurs
        for col in ['mvrv_z_score', 'fear_greed_index']:
            # Utiliser pd.to_numeric avec errors='coerce' pour transformer les non-numériques en NaN
            # Puis fillna(0) pour gérer les NaN résultants (ou une autre valeur par défaut)
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        # --- FIN DE LA NOUVELLE LOGIQUE ---


        # Simulations si non disponibles (logique existante)
        if 'RSI14' not in df.columns:
            df['RSI14'] = np.random.uniform(20, 80, len(df))
        if 'MM200' not in df.columns and len(df) >= 200:
            df['MM200'] = df['price_usd'].rolling(window=200).mean().fillna(method='bfill')
        elif 'MM200' not in df.columns:
            df['MM200'] = df['price_usd']
        if 'CPI (%)' not in df.columns:
            df['CPI (%)'] = np.random.uniform(2.5, 3.5, len(df))
        if 'M2 (B$)' not in df.columns:
            df['M2 (B$)'] = np.linspace(21000, 22000, len(df))
        if 'CME Gap Present' not in df.columns:
            df['CME Gap Present'] = np.random.choice([True, False], len(df))

        return df

    except Exception as e:
        st.error(f"Erreur lors du chargement des données depuis PostgreSQL : {e}")
        logger.error(f"Erreur détaillée lors du chargement des données : {e}\n{traceback.format_exc()}")
        return pd.DataFrame()

# Configuration de la page
st.set_page_config(layout="wide", page_title="Portefeuille Bitcoin", page_icon="💼")

# Initialisation du session state pour persistance des données
if 'portfolio_data' not in st.session_state:
    st.session_state.portfolio_data = []

if 'show_form' not in st.session_state:
    st.session_state.show_form = False

# Fonctions utilitaires
@st.cache_data(ttl=300)  # Cache de 5 minutes
def get_current_btc_price():
    """Récupère le prix actuel du Bitcoin via l'API CoinGecko"""
    try:
        response = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd")
        if response.status_code == 200:
            return response.json()['bitcoin']['usd']
    except:
        pass
    
    # Fallback vers la base de données
    try:
        engine = get_db_connection()
        data = load_real_data(engine)
        data = rename_columns(data)
        return float(data.iloc[-1]['Prix BTC ($)']) if 'Prix BTC ($)' in data.columns else None
    except:
        return None

def calculate_portfolio_metrics(portfolio_data, current_price):
    """Calcule les métriques du portefeuille"""
    if not portfolio_data or current_price is None:
        return None
    
    total_btc = 0
    total_invested = 0
    total_fees = 0
    transactions = []
    
    for transaction in portfolio_data:
        amount = transaction['quantite']
        price = transaction['prix_achat']
        fees = transaction['fees']
        
        total_btc += amount
        invested = amount * price
        total_invested += invested
        total_fees += fees
        
        transactions.append({
            'date': transaction['date'],
            'amount': amount,
            'price': price,
            'invested': invested,
            'fees': fees,
            'current_value': amount * current_price
        })
    
    current_value = total_btc * current_price
    total_cost = total_invested + total_fees
    pnl = current_value - total_cost
    pnl_percentage = (pnl / total_cost * 100) if total_cost > 0 else 0
    average_buy_price = total_invested / total_btc if total_btc > 0 else 0
    
    return {
        'total_btc': total_btc,
        'total_invested': total_invested,
        'total_fees': total_fees,
        'total_cost': total_cost,
        'current_value': current_value,
        'pnl': pnl,
        'pnl_percentage': pnl_percentage,
        'average_buy_price': average_buy_price,
        'current_price': current_price,
        'transactions': transactions
    }

def format_currency(amount):
    """Formate un montant en devise"""
    return f"${amount:,.2f}"

def format_btc(amount):
    """Formate un montant en BTC"""
    return f"{amount:.8f} BTC"

# Titre principal
st.title("💼 Gestionnaire de Portefeuille Bitcoin")

st.markdown("""
## 📊 Suivez votre investissement Bitcoin en temps réel

Saisissez vos achats de Bitcoin pour analyser votre performance, calculer vos gains/pertes, 
et obtenir des insights détaillés sur votre stratégie d'investissement.
""")

# Récupération du prix actuel
current_price = get_current_btc_price()

if current_price is None:
    st.error("❌ Impossible de récupérer le prix actuel du Bitcoin. Veuillez réessayer plus tard.")
    st.stop()

# Affichage du prix actuel
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    st.metric("💰 Prix Bitcoin Actuel", format_currency(current_price))

# Section d'ajout de transactions
st.markdown("---")
st.header("➕ Gestion des Transactions")

col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    if st.button("🆕 Ajouter un Achat", type="primary"):
        st.session_state.show_form = True

with col2:
    if st.button("🗑️ Vider le Portefeuille"):
        st.session_state.portfolio_data = []
        st.session_state.show_form = False
        st.rerun()

# Formulaire d'ajout de transaction
if st.session_state.show_form:
    st.subheader("📝 Nouvel Achat Bitcoin")
    
    with st.form("add_transaction"):
        col1, col2 = st.columns(2)
        
        with col1:
            date_achat = st.date_input(
                "📅 Date d'achat",
                value=datetime.now().date(),
                max_value=datetime.now().date(),
                help="Date à laquelle vous avez acheté le Bitcoin"
            )
            
            quantite = st.number_input(
                "₿ Quantité de BTC",
                min_value=0.00000001,
                value=0.01,
                step=0.001,
                format="%.8f",
                help="Quantité de Bitcoin achetée"
            )
        
        with col2:
            prix_achat = st.number_input(
                "💵 Prix d'achat (USD)",
                min_value=0.01,
                value=float(current_price),
                step=0.01,
                format="%.2f",
                help="Prix unitaire du Bitcoin au moment de l'achat"
            )
            
            fees = st.number_input(
                "💸 Frais (USD)",
                min_value=0.0,
                value=0.0,
                step=0.01,
                format="%.2f",
                help="Frais de transaction et de plateforme"
            )
        
        # Calcul instantané
        montant_investi = quantite * prix_achat
        total_cost = montant_investi + fees
        
        st.markdown(f"""
        **💡 Résumé de la transaction :**
        - Montant investi : {format_currency(montant_investi)}
        - Frais : {format_currency(fees)}
        - **Coût total : {format_currency(total_cost)}**
        """)
        
        submitted = st.form_submit_button("✅ Ajouter la Transaction", type="primary")
        
        if submitted:
            new_transaction = {
        'date': date_achat,
        'quantite': quantite,
        'prix_achat': prix_achat,
                'fees': fees,
                'timestamp': datetime.now()
            }
            st.session_state.portfolio_data.append(new_transaction)
            st.session_state.show_form = False
            st.success(f"✅ Transaction ajoutée ! {format_btc(quantite)} pour {format_currency(total_cost)}")
            st.rerun()
    
    # Bouton annuler en dehors du formulaire
    if st.button("❌ Annuler", key="cancel_transaction"):
        st.session_state.show_form = False
        st.rerun()

# Section principale : Analyse du portefeuille
if st.session_state.portfolio_data:
    st.markdown("---")
    st.header("📈 Analyse de Votre Portefeuille")
    
    # Calcul des métriques
    metrics = calculate_portfolio_metrics(st.session_state.portfolio_data, current_price)
    
    if metrics:
        # Métriques principales
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "💎 Total BTC",
                format_btc(metrics['total_btc']),
                help="Quantité totale de Bitcoin dans votre portefeuille"
            )
        
        with col2:
            st.metric(
                "💰 Valeur Actuelle",
                format_currency(metrics['current_value']),
                help="Valeur actuelle de votre portefeuille en USD"
            )
        
        with col3:
            pnl_color = "normal" if metrics['pnl'] >= 0 else "inverse"
            st.metric(
                "📊 Gains/Pertes",
                format_currency(metrics['pnl']),
                delta=f"{metrics['pnl_percentage']:+.2f}%",
                help="Profit ou perte par rapport à votre investissement initial"
            )
        
        with col4:
            st.metric(
                "📉 Prix Moyen d'Achat",
                format_currency(metrics['average_buy_price']),
                delta=f"{((current_price - metrics['average_buy_price']) / metrics['average_buy_price'] * 100):+.2f}%",
                help="Prix moyen pondéré de vos achats"
            )
        
        # Métriques détaillées
        st.subheader("📋 Détails Financiers")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            **💸 Investissement Total**
            - Montant investi : {format_currency(metrics['total_invested'])}
            - Frais total : {format_currency(metrics['total_fees'])}
            - **Coût total : {format_currency(metrics['total_cost'])}**
            """)
        
        with col2:
            roi_percentage = metrics['pnl_percentage']
            roi_color = "🟢" if roi_percentage >= 0 else "🔴"
            st.markdown(f"""
            **📈 Performance**
            - ROI : {roi_color} {roi_percentage:+.2f}%
            - Plus-value : {format_currency(metrics['pnl'])}
            - Multiplicateur : {metrics['current_value'] / metrics['total_cost']:.2f}x
            """)
        
        with col3:
            breakeven_price = metrics['total_cost'] / metrics['total_btc']
            distance_to_breakeven = ((current_price - breakeven_price) / breakeven_price * 100)
            st.markdown(f"""
            **⚖️ Seuil de Rentabilité**
            - Prix d'équilibre : {format_currency(breakeven_price)}
            - Distance : {distance_to_breakeven:+.2f}%
            - {"✅ Profitable" if current_price > breakeven_price else "❌ En perte"}
            """)
        
        # Graphique d'évolution du portefeuille
        st.subheader("📊 Évolution de Votre Portefeuille")
        
        # Préparation des données pour le graphique
        df_transactions = pd.DataFrame(metrics['transactions'])
        df_transactions['date'] = pd.to_datetime(df_transactions['date'])
        df_transactions = df_transactions.sort_values('date')
        
        # Calcul de l'évolution cumulative
        df_transactions['cumulative_btc'] = df_transactions['amount'].cumsum()
        df_transactions['cumulative_invested'] = df_transactions['invested'].cumsum()
        df_transactions['cumulative_fees'] = df_transactions['fees'].cumsum()
        df_transactions['cumulative_cost'] = df_transactions['cumulative_invested'] + df_transactions['cumulative_fees']
        df_transactions['current_portfolio_value'] = df_transactions['cumulative_btc'] * current_price
        df_transactions['cumulative_pnl'] = df_transactions['current_portfolio_value'] - df_transactions['cumulative_cost']
        
        # Graphique principal
        fig = go.Figure()
        
        # Ligne de valeur actuelle du portefeuille
        fig.add_trace(go.Scatter(
            x=df_transactions['date'],
            y=df_transactions['current_portfolio_value'],
            mode='lines+markers',
            name='Valeur Actuelle',
            line=dict(color='#1f77b4', width=3),
            hovertemplate='<b>%{x}</b><br>' +
                         'Valeur: %{y:$,.2f}<br>' +
                         '<extra></extra>'
        ))
        
        # Ligne de coût cumulé
        fig.add_trace(go.Scatter(
            x=df_transactions['date'],
            y=df_transactions['cumulative_cost'],
            mode='lines+markers',
            name='Coût Cumulé',
            line=dict(color='#ff7f0e', width=2, dash='dash'),
            hovertemplate='<b>%{x}</b><br>' +
                         'Coût: %{y:$,.2f}<br>' +
                         '<extra></extra>'
        ))
        
        # Zone de profit/perte
        fig.add_trace(go.Scatter(
            x=df_transactions['date'],
            y=df_transactions['cumulative_pnl'],
            mode='lines',
            name='Profit/Perte',
            line=dict(color='green' if metrics['pnl'] >= 0 else 'red', width=2),
            fill='tozeroy',
            fillcolor=f"rgba({'0,255,0' if metrics['pnl'] >= 0 else '255,0,0'},0.1)",
            hovertemplate='<b>%{x}</b><br>' +
                         'P&L: %{y:$,.2f}<br>' +
                         '<extra></extra>'
        ))
        
        fig.update_layout(
            title="Évolution de Votre Portefeuille Bitcoin",
            xaxis_title="Date",
            yaxis_title="Valeur (USD)",
            hovermode='x unified',
            height=500,
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Graphiques de répartition
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🥧 Répartition par Achat")
            
            fig_pie = px.pie(
                df_transactions,
                values='invested',
                names=[f"Achat {i+1}" for i in range(len(df_transactions))],
                title="Répartition des Investissements"
            )
            fig_pie.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            st.subheader("📅 Performance par Achat")
            
            # Calcul de la performance de chaque achat
            df_perf = df_transactions.copy()
            df_perf['individual_pnl'] = (current_price - df_perf['price']) * df_perf['amount'] - df_perf['fees']
            df_perf['individual_pnl_pct'] = (df_perf['individual_pnl'] / (df_perf['invested'] + df_perf['fees'])) * 100
            
            fig_bar = px.bar(
                df_perf,
                x=[f"Achat {i+1}" for i in range(len(df_perf))],
                y='individual_pnl_pct',
                color='individual_pnl_pct',
                color_continuous_scale=['red', 'yellow', 'green'],
                title="ROI par Achat (%)"
            )
            fig_bar.update_layout(showlegend=False)
            st.plotly_chart(fig_bar, use_container_width=True)
        
        # Tableau détaillé des transactions
        st.subheader("📋 Historique Détaillé des Transactions")
        
        # Préparation du tableau d'affichage
        display_df = df_transactions.copy()
        display_df['Date'] = display_df['date'].dt.strftime('%Y-%m-%d')
        display_df['Quantité BTC'] = display_df['amount'].apply(lambda x: f"{x:.8f}")
        display_df['Prix d\'Achat'] = display_df['price'].apply(lambda x: f"${x:,.2f}")
        display_df['Montant Investi'] = display_df['invested'].apply(lambda x: f"${x:,.2f}")
        display_df['Frais'] = display_df['fees'].apply(lambda x: f"${x:,.2f}")
        display_df['Valeur Actuelle'] = display_df['current_value'].apply(lambda x: f"${x:,.2f}")
        
        # Calcul du P&L individuel
        individual_pnl = []
        individual_pnl_pct = []
        for _, row in display_df.iterrows():
            pnl = row['current_value'] - row['invested'] - row['fees']
            pnl_pct = (pnl / (row['invested'] + row['fees'])) * 100
            individual_pnl.append(f"${pnl:,.2f}")
            individual_pnl_pct.append(f"{pnl_pct:+.2f}%")
        
        display_df['Gains/Pertes'] = individual_pnl
        display_df['ROI'] = individual_pnl_pct
        
        # Sélection des colonnes à afficher
        columns_to_show = [
            'Date', 'Quantité BTC', 'Prix d\'Achat', 'Montant Investi', 
            'Frais', 'Valeur Actuelle', 'Gains/Pertes', 'ROI'
        ]
        
        st.dataframe(
            display_df[columns_to_show],
            use_container_width=True,
            hide_index=True
        )
        
        # Bouton d'export
        if st.button("📥 Exporter les Données"):
            csv = display_df[columns_to_show].to_csv(index=False)
            st.download_button(
                label="💾 Télécharger CSV",
                data=csv,
                file_name=f"portfolio_bitcoin_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
        
        # Section d'analyse avancée
        st.markdown("---")
        st.header("🔍 Analyse Avancée")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💡 Insights")
            
            # Calculs d'insights
            best_purchase = df_transactions.loc[df_transactions['price'].idxmin()]
            worst_purchase = df_transactions.loc[df_transactions['price'].idxmax()]
            
            st.markdown(f"""
            **🎯 Meilleur Achat**
            - Date : {best_purchase['date'].strftime('%Y-%m-%d')}
            - Prix : {format_currency(best_purchase['price'])}
            - Quantité : {format_btc(best_purchase['amount'])}
            
            **😅 Achat le Plus Cher**
            - Date : {worst_purchase['date'].strftime('%Y-%m-%d')}
            - Prix : {format_currency(worst_purchase['price'])}
            - Quantité : {format_btc(worst_purchase['amount'])}
            
            **📊 Statistiques**
            - Nombre d'achats : {len(df_transactions)}
            - Période d'investissement : {(df_transactions['date'].max() - df_transactions['date'].min()).days} jours
            - Investissement moyen : {format_currency(metrics['total_invested'] / len(df_transactions))}
            """)
        
        with col2:
            st.subheader("🎯 Objectifs de Prix")
            
            targets = [1.1, 1.25, 1.5, 2.0, 3.0, 5.0]
            
            st.markdown("**Prix cibles pour différents ROI :**")
            for target in targets:
                target_price = metrics['total_cost'] / metrics['total_btc'] * target
                target_roi = (target - 1) * 100
                target_value = metrics['total_btc'] * target_price
                target_profit = target_value - metrics['total_cost']
                
                st.markdown(f"""
                - **{target_roi:+.0f}% ROI** : {format_currency(target_price)} 
                  *(Profit: {format_currency(target_profit)})*
                """)
        
        # Calculateur de scenario
        st.subheader("🧮 Calculateur de Scénarios")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            scenario_price = st.number_input(
                "Prix Bitcoin hypothétique ($)",
                min_value=1000.0,
                max_value=1000000.0,
                value=float(current_price * 1.5),
                step=1000.0
            )
        
        with col2:
            scenario_value = metrics['total_btc'] * scenario_price
            scenario_pnl = scenario_value - metrics['total_cost']
            scenario_roi = (scenario_pnl / metrics['total_cost']) * 100
            
            st.metric("Valeur du Portefeuille", format_currency(scenario_value))
        
        with col3:
            st.metric(
                "Gains/Pertes",
                format_currency(scenario_pnl),
                delta=f"{scenario_roi:+.2f}%"
            )
    # -----------------------
    # Chargement des données
    # -----------------------
    engine = get_db_connection()
    data = load_real_data(engine)

    if data.empty:
        st.error("❌ Impossible de charger les données depuis la base PostgreSQL.")
        st.stop()

    # Renommer les colonnes pour l’interface utilisateur
    data = data.rename(columns={
        'date': 'Date',
        'price_usd': 'BTC/USD',
        'active_addresses': 'Adresses actives (k)',
        'mvrv_z_score': 'Z-Score MVRV',
        'fear_greed_index': 'Fear & Greed Index'
    })

    # Vérification des colonnes essentielles
    required_cols = ['Date', 'BTC/USD', 'RSI14', 'MM200', 'Adresses actives (k)',
                    'Z-Score MVRV', 'CPI (%)', 'M2 (B$)', 'Fear & Greed Index', 'CME Gap Present']
    # -----------------------
    # UI
    # -----------------------
    st.title("CryptoBot - Tableau de bord décisionnel")

    # Résumé synthétique
    st.header("📈 Résumé de la tendance actuelle")
    latest = data.iloc[-1]
    st.metric("Cours BTC/USD", f"{latest['BTC/USD']:.0f} $")

else:
    # Message si aucune transaction
    st.markdown("---")
    st.info("""
    👆 **Commencez par ajouter vos premiers achats Bitcoin !**
    
    Cliquez sur "Ajouter un Achat" pour commencer à suivre votre portefeuille.
    Vous pourrez alors :
    
    - 📈 Suivre votre performance en temps réel
    - 💰 Calculer vos gains et pertes
    - 📊 Analyser vos stratégies d'achat
    - 🎯 Définir des objectifs de prix
    - 📥 Exporter vos données
    """)

# Footer avec informations importantes
st.markdown("---")
st.markdown("""
### 📝 Notes Importantes

- **💾 Persistance** : Vos données sont sauvegardées pendant votre session
- **🔒 Confidentialité** : Aucune donnée n'est stockée sur nos serveurs
- **💰 Prix en temps réel** : Mis à jour toutes les 5 minutes via CoinGecko
- **📊 Calculs** : Incluent les frais de transaction pour plus de précision

⚠️ **Avertissement** : Cet outil est fourni à des fins éducatives. 
Les performances passées ne préjugent pas des résultats futurs.
""")

# CSS pour améliorer l'apparence
st.markdown("""
<style>
.metric-container {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #1f77b4;
}
</style>
""", unsafe_allow_html=True)

