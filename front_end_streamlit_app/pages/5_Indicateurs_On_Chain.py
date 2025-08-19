import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from utils.data_loader import get_db_connection, load_real_data, rename_columns, filter_by_date

# Configuration de la page
st.set_page_config(layout="wide", page_title="Indicateurs On-Chain Bitcoin", page_icon="⛓️")

# Chargement des données
engine = get_db_connection()
data = load_real_data(engine)
data = rename_columns(data)
data_filtered = filter_by_date(data)

# Titre principal
st.title("⛓️ Indicateurs On-Chain Bitcoin")

# Introduction générale
st.markdown("""
## 📋 Introduction aux Métriques On-Chain

Les **indicateurs on-chain** analysent directement les données de la blockchain Bitcoin pour révéler l'activité économique réelle du réseau. 
Contrairement aux indicateurs de prix qui reflètent le sentiment du marché, les métriques on-chain montrent l'utilisation effective du réseau Bitcoin.

Ces données sont **transparentes**, **vérifiables** et **impossibles à manipuler**, ce qui en fait des outils d'analyse particulièrement fiables pour comprendre la santé fondamentale du réseau Bitcoin.
""")

# Section éducative sur les adresses Bitcoin
st.markdown("---")
st.header("🏠 Comprendre les Adresses Bitcoin")

with st.expander("📚 **Qu'est-ce qu'une adresse Bitcoin ?**", expanded=False):
    st.markdown("""
    ### 🔑 Définition
    Une **adresse Bitcoin** est comme un numéro de compte bancaire unique qui permet de recevoir des bitcoins. 
    C'est une chaîne de caractères alphanumériques (lettres et chiffres) qui identifie de manière unique une destination pour une transaction.
    
    ### 📝 Types d'adresses Bitcoin
    
    **1. Legacy (P2PKH) - Commencent par "1"**
    - Format original de Bitcoin
    - Exemple : `1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa`
    - Plus anciennes mais toujours largement utilisées
    
    **2. Script Hash (P2SH) - Commencent par "3"**
    - Permettent des fonctionnalités avancées (multi-signature)
    - Exemple : `3J98t1WpEZ73CNmQviecrnyiWrnqRhWNLy`
    - Plus flexibles pour les contrats intelligents
    
    **3. Bech32 (SegWit) - Commencent par "bc1"**
    - Format le plus récent et efficace
    - Exemple : `bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh`
    - Frais de transaction réduits, plus sécurisées
    
    ### 🔐 Sécurité et Propriété
    - Chaque adresse est liée à une **clé privée** (mot de passe secret)
    - **Qui contrôle la clé privée contrôle les bitcoins** de cette adresse
    - Une adresse peut être utilisée plusieurs fois, mais il est recommandé d'en utiliser une nouvelle pour chaque transaction (confidentialité)
    
    ### 🌐 Visibilité et Transparence
    - **Toutes les transactions** sont visibles sur la blockchain
    - On peut voir le **solde** et l'**historique** de n'importe quelle adresse
    - Cependant, l'**identité** du propriétaire reste anonyme (pseudonymie)
    """)

with st.expander("🔍 **Différence entre Adresses Uniques et Adresses Actives**", expanded=False):
    st.markdown("""
    ### 📊 Adresses Uniques
    - **Définition** : Nombre total d'adresses différentes qui ont participé à au moins une transaction sur une période donnée
    - **Calcul** : Comptage de toutes les adresses (émettrices et réceptrices) impliquées dans les transactions d'une journée
    - **Importance** : Mesure l'adoption et la diffusion du réseau Bitcoin
    
    ### ⚡ Adresses Actives  
    - **Définition** : Adresses qui ont effectué au moins une transaction (envoi) durant une période donnée
    - **Calcul** : Seules les adresses qui ont **émis** des transactions sont comptées
    - **Importance** : Mesure l'activité économique réelle et l'utilisation du réseau
    
    ### 📈 Pourquoi c'est Important ?
    - **Croissance du réseau** : Plus d'adresses actives = plus d'utilisateurs
    - **Adoption institutionnelle** : Les pics peuvent indiquer l'arrivée de nouveaux acteurs importants
    - **Activité économique** : Corrélation avec les cycles économiques du Bitcoin
    - **Santé du réseau** : Un réseau avec beaucoup d'adresses actives est plus résilient
    """)

# Section principale des indicateurs
st.markdown("---")
st.header("📊 Métriques On-Chain en Temps Réel")

# Indicateur 1: Adresses Actives
if 'Adresses actives (k)' in data_filtered.columns:
    st.subheader("👥 Adresses Actives (milliers)")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Graphique avec zones colorées
        fig = go.Figure()
        
        # Données pour le graphique
        dates = data_filtered['Date']
        addresses = data_filtered['Adresses actives (k)']
        
        # Ligne principale
        fig.add_trace(go.Scatter(
            x=dates,
            y=addresses,
            mode='lines',
            name='Adresses Actives',
            line=dict(color='#FF6B35', width=2),
            hovertemplate='<b>%{x}</b><br>' +
                         'Adresses Actives: %{y:.0f}k<br>' +
                         '<extra></extra>'
        ))
        
        # Zones d'interprétation (basées sur des seuils historiques)
        if not addresses.empty:
            max_val = addresses.max()
            min_val = addresses.min()
            avg_val = addresses.mean()
            
            # Zone faible activité (en dessous de la moyenne)
            fig.add_hline(y=avg_val, line_dash="dot", line_color="gray", 
                         annotation_text="Moyenne historique")
            
            # Zone haute activité (au-dessus de 80% du max)
            high_threshold = min_val + (max_val - min_val) * 0.8
            fig.add_hline(y=high_threshold, line_dash="dash", line_color="green", 
                         annotation_text="Forte activité")
        
        fig.update_layout(
            title="Évolution des Adresses Actives Bitcoin",
            xaxis_title="Date",
            yaxis_title="Adresses Actives (milliers)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Métriques récentes
        if not data_filtered.empty:
            latest_addresses = data_filtered['Adresses actives (k)'].iloc[-1]
            prev_addresses = data_filtered['Adresses actives (k)'].iloc[-2] if len(data_filtered) > 1 else latest_addresses
            change = latest_addresses - prev_addresses
            change_pct = (change / prev_addresses * 100) if prev_addresses != 0 else 0
            
            st.metric(
                label="Adresses Actives Actuelles",
                value=f"{latest_addresses:,.0f}k",
                delta=f"{change_pct:+.1f}%"
            )
            
            # Moyenne sur 30 jours
            avg_30d = data_filtered['Adresses actives (k)'].tail(30).mean()
            st.metric(
                label="Moyenne 30 jours",
                value=f"{avg_30d:,.0f}k"
            )
            
            # Maximum historique
            max_addresses = data_filtered['Adresses actives (k)'].max()
            st.metric(
                label="Record Historique",
                value=f"{max_addresses:,.0f}k"
            )
    
    # Explication de l'indicateur
    with st.expander("💡 **Interprétation des Adresses Actives**", expanded=False):
        st.markdown("""
        ### 📈 Signification
        - **Forte activité (>800k)** : Période de bull market, adoption massive, FOMO
        - **Activité modérée (400-800k)** : Période normale, utilisation régulière
        - **Faible activité (<400k)** : Bear market, consolidation, HODLing
        
        ### 🔄 Corrélations
        - **Prix** : Généralement corrélé positivement avec le prix du Bitcoin
        - **Volume** : Les pics d'adresses actives coïncident souvent avec les pics de volume
        - **Volatilité** : Plus d'adresses actives = plus de volatilité à court terme
        
        ### 📊 Utilisation pour l'Investissement
        - **Signal d'achat** : Augmentation soutenue des adresses actives
        - **Signal de vente** : Chute drastique de l'activité
        - **Confirmation de tendance** : Valide les mouvements de prix
        """)
    
    # Table des données téléchargeables
    st.subheader("📋 Données Historiques des Adresses Actives")
    display_data = data_filtered[['Date', 'Adresses actives (k)']].copy()
    display_data['Date'] = pd.to_datetime(display_data['Date']).dt.strftime('%Y-%m-%d')
    
    # Ajouter une colonne d'interprétation
    if not display_data.empty:
        avg_addresses = display_data['Adresses actives (k)'].mean()
        display_data['Niveau d\'Activité'] = display_data['Adresses actives (k)'].apply(
            lambda x: "🔥 Très Élevé" if x > avg_addresses * 1.5
                     else "🟢 Élevé" if x > avg_addresses * 1.2
                     else "🟡 Modéré" if x > avg_addresses * 0.8
                     else "🔴 Faible"
        )
    
    st.dataframe(display_data, use_container_width=True)

# Séparateur
st.markdown("---")

# Indicateur 2: Volume On-Chain
if 'Onchain Volume' in data_filtered.columns:
    st.subheader("💰 Volume On-Chain")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure()
        
        dates = data_filtered['Date']
        volume = data_filtered['Onchain Volume']
        
        fig.add_trace(go.Scatter(
            x=dates,
            y=volume,
            mode='lines',
            name='Volume On-Chain',
            line=dict(color='#4ECDC4', width=2),
            hovertemplate='<b>%{x}</b><br>' +
                         'Volume: %{y:.2e} BTC<br>' +
                         '<extra></extra>'
        ))
        
        fig.update_layout(
            title="Volume de Transactions On-Chain",
            xaxis_title="Date",
            yaxis_title="Volume (BTC)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if not data_filtered.empty:
            latest_volume = data_filtered['Onchain Volume'].iloc[-1]
            st.metric(
                label="Volume Actuel",
                value=f"{latest_volume:,.0f} BTC"
            )
    
    with st.expander("💡 **Comprendre le Volume On-Chain**", expanded=False):
        st.markdown("""
        ### 📊 Définition
        Le **volume on-chain** représente la quantité totale de bitcoins transférés sur la blockchain pendant une période donnée.
        
        ### 🔍 Analyse
        - **Volume élevé** : Activité économique intense, possibles mouvements institutionnels
        - **Volume faible** : Période de HODLing, consolidation du marché
        - **Pics soudains** : Événements majeurs, liquidations, adoption institutionnelle
        
        ### ⚠️ Points d'Attention
        - Inclut les transactions internes d'exchanges
        - Peut être gonflé par les mixers et services de confidentialité
        - À analyser en corrélation avec le prix et les adresses actives
        """)

# Indicateur 3: Hashrate
if 'Hashrate' in data_filtered.columns:
    st.subheader("⚡ Hashrate du Réseau")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure()
        
        dates = data_filtered['Date']
        hashrate = data_filtered['Hashrate']
        
        fig.add_trace(go.Scatter(
            x=dates,
            y=hashrate,
            mode='lines',
            name='Hashrate',
            line=dict(color='#FFE66D', width=2),
            hovertemplate='<b>%{x}</b><br>' +
                         'Hashrate: %{y:.2e} H/s<br>' +
                         '<extra></extra>'
        ))
        
        fig.update_layout(
            title="Évolution du Hashrate Bitcoin",
            xaxis_title="Date",
            yaxis_title="Hashrate (H/s)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if not data_filtered.empty:
            latest_hashrate = data_filtered['Hashrate'].iloc[-1]
            st.metric(
                label="Hashrate Actuel",
                value=f"{latest_hashrate:.2e} H/s"
            )
    
    with st.expander("💡 **Importance du Hashrate**", expanded=False):
        st.markdown("""
        ### 🔒 Sécurité du Réseau
        Le **hashrate** mesure la puissance de calcul totale dédiée au minage de Bitcoin. 
        Plus le hashrate est élevé, plus le réseau est sécurisé contre les attaques.
        
        ### 📈 Indicateur de Confiance
        - **Hashrate croissant** : Les mineurs investissent, confiance dans Bitcoin
        - **Hashrate stable** : Réseau mature et fiable
        - **Chute du hashrate** : Possible migration des mineurs, événements géopolitiques
        
        ### 💡 Relation avec le Prix
        - **Corrélation positive à long terme** avec le prix du Bitcoin
        - Les mineurs suivent la rentabilité (prix vs coûts d'électricité)
        - Un hashrate record est souvent un signal haussier à long terme
        """)

# Indicateur 4: Nombre de Transactions
if 'Nombre de transactions' in data_filtered.columns:
    st.subheader("📊 Nombre de Transactions")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure()
        
        dates = data_filtered['Date']
        transactions = data_filtered['Nombre de transactions']
        
        fig.add_trace(go.Scatter(
            x=dates,
            y=transactions,
            mode='lines',
            name='Transactions',
            line=dict(color='#A8E6CF', width=2),
            hovertemplate='<b>%{x}</b><br>' +
                         'Transactions: %{y:,.0f}<br>' +
                         '<extra></extra>'
        ))
        
        fig.update_layout(
            title="Nombre Quotidien de Transactions",
            xaxis_title="Date",
            yaxis_title="Nombre de Transactions",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if not data_filtered.empty:
            latest_tx = data_filtered['Nombre de transactions'].iloc[-1]
            st.metric(
                label="Transactions Récentes",
                value=f"{latest_tx:,.0f}"
            )
    
    with st.expander("💡 **Analyse des Transactions**", expanded=False):
        st.markdown("""
        ### 📈 Utilisation du Réseau
        Le nombre de transactions reflète l'**utilisation réelle** du réseau Bitcoin comme moyen de paiement et de transfert de valeur.
        
        ### 🔄 Cycles d'Adoption
        - **Bull market** : Augmentation des transactions (spéculation + adoption)
        - **Bear market** : Diminution des transactions (moins d'activité spéculative)
        - **Adoption mainstream** : Croissance soutenue à long terme
        
        ### ⚠️ Limitations
        - Impacté par les solutions de seconde couche (Lightning Network)
        - Les exchanges effectuent de nombreuses transactions internes
        - Les frais élevés peuvent réduire le nombre de petites transactions
        """)

# Indicateur 5: CME Gap
if 'CME Gap Present' in data_filtered.columns:
    st.subheader("📈 Présence d'un CME Gap")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure()
        
        dates = data_filtered['Date']
        gaps = data_filtered['CME Gap Present']
        
        fig.add_trace(go.Bar(
            x=dates,
            y=gaps,
            name='CME Gap',
            marker_color='#FF9999',
            hovertemplate='<b>%{x}</b><br>' +
                         'Gap Present: %{y}<br>' +
                         '<extra></extra>'
        ))
        
        fig.update_layout(
            title="Présence de CME Gaps",
            xaxis_title="Date",
            yaxis_title="Gap Present (1=Oui, 0=Non)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if not data_filtered.empty:
            recent_gaps = data_filtered['CME Gap Present'].tail(7).sum()
            st.metric(
                label="Gaps cette semaine",
                value=f"{recent_gaps:.0f}"
            )
    
    with st.expander("💡 **Qu'est-ce qu'un CME Gap ?**", expanded=False):
        st.markdown("""
        ### 🏢 Chicago Mercantile Exchange (CME)
        Le **CME** est une bourse traditionnelle qui propose des contrats à terme sur Bitcoin. 
        Contrairement au marché spot qui fonctionne 24h/24, le CME ferme le week-end.
        
        ### 📊 Formation des Gaps
        Un **gap** se forme quand le prix d'ouverture du lundi sur le CME est différent du prix de clôture du vendredi.
        Cela arrive quand Bitcoin continue de bouger pendant que le CME est fermé.
        
        ### 🎯 Théorie du "Gap Fill"
        - **90% des gaps sont comblés** historiquement
        - Le prix tend à revenir vers le niveau du gap
        - Peut servir d'objectif de prix à court terme
        
        ### 📈 Stratégie d'Investissement
        - **Gap vers le haut** : Possible correction baissière pour combler
        - **Gap vers le bas** : Possible rebond haussier pour combler
        - **Attention** : Pas une règle absolue, surtout en période de forte tendance
        """)

# Section conclusion
st.markdown("---")
st.header("🎯 Synthèse des Indicateurs On-Chain")

st.markdown("""
### 📊 **Comment Utiliser ces Métriques**

1. **Vue d'ensemble** : Analysez tous les indicateurs ensemble, pas individuellement
2. **Tendances** : Concentrez-vous sur les évolutions plutôt que sur les valeurs absolues
3. **Corrélations** : Cherchez des confirmations entre différents indicateurs
4. **Contexte** : Intégrez toujours le contexte macroéconomique et les actualités

### 🚨 **Points d'Attention**

- Les métriques on-chain sont des **indicateurs retardés** (lag de quelques jours)
- Elles reflètent l'activité passée, pas les intentions futures
- Les événements exceptionnels peuvent créer des anomalies temporaires
- Toujours croiser avec l'analyse technique et fondamentale

### 💡 **Avantages des Indicateurs On-Chain**

- **Transparence totale** : Données vérifiables sur la blockchain
- **Impossible à manipuler** : Reflet de l'activité économique réelle
- **Perspective long terme** : Excellents pour comprendre les cycles de Bitcoin
- **Complémentaires** : Enrichissent l'analyse technique traditionnelle

Les indicateurs on-chain sont particulièrement utiles pour les investisseurs à long terme qui cherchent à comprendre la santé fondamentale du réseau Bitcoin au-delà des fluctuations de prix à court terme.
""")

# Footer avec avertissement
st.markdown("---")
st.warning("""
⚠️ **Avertissement Important** : Ces indicateurs on-chain sont fournis à des fins éducatives et d'analyse. 
Ils ne constituent pas des conseils en investissement. Les performances passées ne préjugent pas des résultats futurs. 
Toujours effectuer ses propres recherches avant tout investissement.
""")