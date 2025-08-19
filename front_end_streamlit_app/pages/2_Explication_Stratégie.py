import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(layout="wide")

# Avertissement important
st.error("⚠️ **AVERTISSEMENT IMPORTANT** ⚠️")
st.markdown("""
**Cette page présente une stratégie d'investissement à titre éducatif uniquement. 
Elle ne constitue EN AUCUN CAS un conseil financier ou en investissement.**

- 📚 **Contenu éducatif** : Les informations sont partagées à des fins pédagogiques
- 🚫 **Pas de conseil financier** : Aucune recommandation d'achat/vente n'est fournie
- 💼 **Responsabilité personnelle** : Chaque investisseur doit faire ses propres recherches
- 🏦 **Consultez un professionnel** : Pour des conseils personnalisés, consultez un conseiller financier agréé
- 🎲 **Risques inhérents** : Tout investissement comporte des risques de perte

**Investissez uniquement ce que vous pouvez vous permettre de perdre.**
""")

st.title("💰 Stratégie DCA (Dollar Cost Averaging) - Guide Complet")

# Table des matières
st.markdown("""
## 📚 Table des Matières
1. [Qu'est-ce que le DCA ?](#qu-est-ce-que-le-dca)
2. [Pourquoi une stratégie 5 ans minimum ?](#pourquoi-5-ans)
3. [Comment utiliser les données de ce dashboard ?](#utiliser-les-données)
4. [Guide pratique mensuel](#guide-mensuel)
5. [Plateformes d'achat recommandées](#plateformes)
6. [Simulation et calculs](#simulation)
7. [Conseils finaux](#conseils-finaux)
""")

st.markdown("---")

# Section 1: Qu'est-ce que le DCA ?
st.header("🎯 1. Qu'est-ce que le DCA (Dollar Cost Averaging) ?")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    ### 📖 **Définition**
    Le **DCA (Dollar Cost Averaging)** est une stratégie d'investissement qui consiste à :
    - Acheter un **montant fixe** de Bitcoin à **intervalles réguliers**
    - **Indépendamment du prix** du moment
    - Sur une **période prolongée** (5 ans minimum recommandé)
    
    ### ✅ **Avantages du DCA**
    - 🎯 **Lisse la volatilité** : Évite les achats au mauvais moment
    - 🧠 **Simplicité** : Pas besoin d'analyser le marché constamment
    - 😌 **Moins de stress** : Approche disciplinée et automatisée
    - 📈 **Moyenne des prix** : Achète plus quand c'est bas, moins quand c'est haut
    - 🏦 **Discipline** : Force à épargner régulièrement
    
    ### ⚠️ **Inconvénients à connaître**
    - 🐌 **Pas optimal** si le marché monte constamment
    - 💸 **Frais répétés** : Coûts de transaction multiples
    - ⏰ **Patience requise** : Résultats sur le long terme
    """)

with col2:
    # Graphique exemple DCA vs volatilité
    dates = pd.date_range(start='2020-01-01', end='2024-12-31', freq='M')[:48]
    prix_btc = [7000, 8500, 6000, 9000, 12000, 8000, 11000, 15000, 
                20000, 17000, 25000, 30000, 45000, 35000, 50000, 40000,
                55000, 65000, 45000, 35000, 40000, 30000, 20000, 25000,
                30000, 35000, 40000, 45000, 50000, 55000, 60000, 58000,
                62000, 70000, 65000, 75000, 80000, 85000, 90000, 95000,
                100000, 105000, 110000, 115000, 108000, 112000, 118000, 120000]
    
    fig = go.Figure()
    
    # Ligne de prix Bitcoin
    fig.add_trace(go.Scatter(
        x=dates, y=prix_btc, 
        mode='lines+markers',
        name='Prix Bitcoin',
        line=dict(color='orange', width=2),
        marker=dict(size=4)
    ))
    
    # Points d'achat DCA (chaque mois)
    fig.add_trace(go.Scatter(
        x=dates, y=prix_btc,
        mode='markers',
        name='Achats DCA',
        marker=dict(
            color='green',
            size=8,
            symbol='circle',
            line=dict(color='darkgreen', width=1)
        )
    ))
    
    # Ligne de prix moyen (simulation DCA)
    prix_moyen_cumule = []
    total_btc = 0
    total_eur = 0
    for i, prix in enumerate(prix_btc):
        total_eur += 100  # 100€ par mois
        total_btc += 100 / prix
        prix_moyen = total_eur / total_btc if total_btc > 0 else 0
        prix_moyen_cumule.append(prix_moyen)
    
    fig.add_trace(go.Scatter(
        x=dates, y=prix_moyen_cumule,
        mode='lines',
        name='Prix moyen DCA',
        line=dict(color='blue', width=2, dash='dash')
    ))
    
    fig.update_layout(
        title="Illustration : DCA vs Volatilité Bitcoin",
        xaxis_title="Date",
        yaxis_title="Prix (€)",
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("💡 **Le DCA permet de lisser la volatilité en achetant régulièrement**")
    st.caption("🟠 Prix Bitcoin | 🟢 Achats mensuels | 🔵 Prix moyen DCA")

# Section 2: Pourquoi 5 ans minimum ?
st.header("⏰ 2. Pourquoi une stratégie 5 ans minimum ?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    ### 🔄 **Cycles Bitcoin**
    - **Halving tous les 4 ans** environ
    - **Cycles haussiers/baissiers** longs
    - **Adoption progressive** institutionnelle
    
    ### 📊 **Données historiques**
    - Sur 4+ ans : **99% de périodes positives**
    - Réduction significative de la volatilité
    - Meilleure performance vs stratégies court terme
    """)

with col2:
    st.markdown("""
    ### 🧠 **Aspect psychologique**
    - **Patience** pour traverser les bear markets
    - **Discipline** face aux fluctuations
    - **Moins d'émotions** liées aux variations
    
    ### 💎 **Effet de composition**
    - **Accumulation progressive** significative
    - **Moyenne d'achat** lissée sur cycles complets
    - **Potentiel de croissance** long terme
    """)

with col3:
    st.markdown("""
    ### 🏦 **Maturité du marché**
    - **Régulation** de plus en plus claire
    - **Adoption institutionnelle** croissante  
    - **Infrastructure** de plus en plus robuste
    
    ### 📈 **Performance**
    - **Réduction des risques** sur long terme
    - **Lissage de la volatilité** 
    - **Optimisation** du ratio risque/rendement
    """)

# Section 3: Comment utiliser les données
st.header("📊 3. Comment utiliser les données de ce dashboard ?")

with st.expander("🎯 **Guide d'utilisation des indicateurs**", expanded=True):
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 📈 **Indicateurs Techniques à surveiller**
        
        **🔴 MVRV Z-Score** 
        - `< 0` : **Zone d'achat privilégiée** → Augmenter le DCA si possible
        - `0-2` : **Zone normale** → DCA standard
        - `> 3` : **Zone de prudence** → Continuer le DCA mais sans augmenter
        
        **📊 Fear & Greed Index**
        - `0-25` **Peur Extrême** : Excellente opportunité DCA
        - `25-50` **Peur** : Bonne période pour DCA  
        - `50-75` **Avidité** : DCA normal
        - `75-100` **Avidité Extrême** : Prudence, DCA sans augmentation
        
        **📉 Prix vs MM200**
        - **Prix < MM200** : Zone d'accumulation favorable
        - **Prix > MM200** : Continuer le DCA régulier
        """)
    
    with col2:
        st.markdown("""
        ### 🎯 **Utilisation pratique mensuelle**
        
        **🗓️ Routine mensuelle suggérée :**
        1. **Début de mois** : Consulter le dashboard
        2. **Analyser** MVRV Z-Score et Fear & Greed
        3. **Ajuster** éventuellement le montant DCA
        4. **Exécuter** l'achat mensuel
        5. **Sécuriser** sur wallet froid (Ledger)
        
        **⚖️ Modulation du DCA :**
        - **Situation normale** : 100% du montant prévu
        - **Zone d'opportunité** : +20-50% si budget le permet
        - **Zone de surchauffe** : Maintenir 100% (pas d'augmentation)
        
        **📝 Suivi recommandé :**
        - Carnet des achats (date, prix, quantité)
        - Calcul du prix moyen pondéré
        - Suivi de la performance globale
        """)

# Section 4: Guide pratique mensuel
st.header("📅 4. Guide Pratique Mensuel")

st.markdown("""
### 🗓️ **Planning Mensuel Recommandé**

**📍 Créneau optimal :** **1er au 5 de chaque mois**
- Évite les effets de fin/début de mois sur les marchés
- Permet d'analyser les données du mois précédent
- Assure une régularité dans l'approche
""")

# Tableau planning mensuel
planning_data = {
    "Étape": [
        "🔍 Analyse Dashboard",
        "📊 Vérification Indicateurs", 
        "💡 Décision Montant",
        "💰 Exécution Achat",
        "🔒 Transfert Sécurisation",
        "📝 Mise à jour Suivi"
    ],
    "Action Détaillée": [
        "Consulter MVRV Z-Score, Fear & Greed Index, prix vs MM200",
        "Évaluer si on est en zone d'accumulation ou de prudence", 
        "Confirmer montant DCA standard ou ajuster selon indicateurs",
        "Effectuer l'achat sur la plateforme choisie",
        "Transférer vers wallet froid (Ledger) si montant significatif",
        "Noter l'achat dans le carnet de bord personnel"
    ],
    "Durée": ["10-15 min", "5 min", "2 min", "5 min", "10 min", "5 min"],
    "Fréquence": ["Mensuel", "Mensuel", "Mensuel", "Mensuel", "Mensuel", "Mensuel"]
}

planning_df = pd.DataFrame(planning_data)
st.dataframe(planning_df, use_container_width=True, hide_index=True)

# Section 5: Plateformes
st.header("🏪 5. Plateformes d'Achat")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 🔄 **Option 1 : Binance + Ledger (Recommandée)**
    
    **✅ Avantages :**
    - 💰 **Frais réduits** : 0.1% spot trading
    - 🎯 **Contrôle total** : Prix exact, timing précis
    - 🔒 **Sécurité maximale** : Stockage sur wallet froid
    - 📊 **Transparence** : Frais et prix visibles
    - 🌍 **Liquidité** : Plus grande bourse au monde
    
    **⚠️ Inconvénients :**
    - 🕐 **Manuel** : Nécessite intervention mensuelle
    - 🧠 **Courbe d'apprentissage** : Setup initial
    - 💸 **Frais de réseau** : Pour transferts vers Ledger
    
    **💡 Processus :**
    1. Connexion Binance → Spot Trading
    2. Achat BTC avec euros (Market Order)
    3. Attendre confirmation
    4. Retrait vers Ledger (frais ~2-5€)
    """)

with col2:
    st.markdown("""
    ### 📱 **Option 2 : Trade Republic (Automatisée)**
    
    **✅ Avantages :**
    - 🤖 **100% Automatique** : Plan d'épargne crypto
    - 😌 **Zero effort** : Une fois configuré, rien à faire
    - 🇪🇺 **Régulation européenne** : Sécurité réglementaire
    - 📱 **Interface simple** : App très ergonomique
    - 🏦 **Intégration bancaire** : Prélèvement automatique
    
    **⚠️ Inconvénients :**
    - 💸 **Spread élevé** : ~1-2% par transaction
    - 🔒 **Custody** : Pas de contrôle des clés privées
    - 📊 **Transparence limitée** : Prix exact non visible
    - 🚫 **Pas de transfert** : Impossible vers wallet perso
    
    **💡 Processus :**
    1. Configuration plan épargne mensuel
    2. Prélèvement automatique chaque mois
    3. Achat automatique de BTC
    4. Stockage sur la plateforme
    """)

# Comparaison coûts
st.subheader("💰 Comparaison des Coûts")

cout_data = {
    "Critère": ["Frais d'achat", "Spread", "Frais de retrait", "Coût total (100€/mois)", "Contrôle", "Automatisation"],
    "Binance + Ledger": ["0.1%", "~0.05%", "2-5€", "~1.5€/mois", "Total", "Manuel"],
    "Trade Republic": ["0%", "1-2%", "Impossible", "~1-2€/mois", "Limité", "Automatique"]
}

cout_df = pd.DataFrame(cout_data)
st.dataframe(cout_df, use_container_width=True, hide_index=True)

# Section 6: Simulation
st.header("🧮 6. Simulation et Calculs")

st.markdown("### 📊 Simulateur DCA Simple")

col1, col2, col3 = st.columns(3)

with col1:
    montant_mensuel = st.number_input("💰 Montant mensuel (€)", min_value=10, max_value=10000, value=100, step=10)

with col2:
    duree_annees = st.number_input("⏰ Durée (années)", min_value=1, max_value=20, value=5, step=1)

with col3:
    prix_btc_moyen = st.number_input("📈 Prix BTC moyen estimé (€)", min_value=1000, max_value=1000000, value=80000, step=1000)

# Calculs simulation
total_investi = montant_mensuel * 12 * duree_annees
btc_accumule = total_investi / prix_btc_moyen
frais_binance = total_investi * 0.001  # 0.1%
frais_trade_republic = total_investi * 0.015  # 1.5%

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("💰 Total Investi", f"{total_investi:,.0f} €")

with col2:
    st.metric("₿ Bitcoin Accumulé", f"{btc_accumule:.4f} BTC")

with col3:
    st.metric("💸 Frais Binance", f"{frais_binance:.0f} €")

with col4:
    st.metric("💸 Frais Trade Republic", f"{frais_trade_republic:.0f} €")

st.info(f"""
📊 **Résumé de la simulation sur {duree_annees} ans :**
- Avec **{montant_mensuel}€/mois**, vous accumuleriez **{btc_accumule:.4f} BTC** 
- Coût total avec **Binance** : {frais_binance:.0f}€ de frais
- Coût total avec **Trade Republic** : {frais_trade_republic:.0f}€ de frais
- **Différence** : {frais_trade_republic - frais_binance:.0f}€ de plus avec Trade Republic
""")

# Section 7: Conseils finaux
st.header("💡 Conseils Finaux")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 🎯 **Do's (À Faire)**
    - ✅ **Restez discipliné** : DCA même en bear market
    - ✅ **Investissez régulièrement** : Même montant chaque mois  
    - ✅ **Sécurisez** : Utilisez un wallet froid
    - ✅ **Éduquez-vous** : Comprenez ce que vous achetez
    - ✅ **Diversifiez** : Bitcoin n'est qu'une partie du portfolio
    - ✅ **Patience** : Vision long terme obligatoire
    """)

with col2:
    st.markdown("""
    ### 🚫 **Don'ts (À Éviter)**
    - ❌ **Timing du marché** : Ne pas essayer de prédire
    - ❌ **Émotions** : Ne pas acheter par FOMO/peur
    - ❌ **Tout ou rien** : Ne pas mettre toutes ses économies
    - ❌ **Arrêter en bear market** : C'est le meilleur moment
    - ❌ **Complexifier** : Garder la stratégie simple
    - ❌ **Oublier les impôts** : Prévoir la fiscalité
    """)

# Footer
st.markdown("---")
st.markdown("""
### 📚 Ressources Complémentaires
- 📖 **Livre** : "The Bitcoin Standard" par Saifedean Ammous
- 🎓 **Formation** : Cours Bitcoin de l'Université de Princeton (gratuit)
- 📊 **Outils** : Ce dashboard pour suivre les indicateurs
- 💬 **Communauté** : Forums Bitcoin français pour échanger

**Rappel** : Cette stratégie nécessite patience, discipline et compréhension des risques. 
Ne jamais investir plus que ce que l'on peut se permettre de perdre.
""")

st.success("✅ **Vous avez maintenant toutes les clés pour mettre en place une stratégie DCA efficace !**")
