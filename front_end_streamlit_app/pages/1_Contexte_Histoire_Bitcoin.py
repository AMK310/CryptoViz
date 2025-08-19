import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime

# Configuration de la page
st.set_page_config(
    page_title="Contexte & Histoire Bitcoin", 
    layout="wide", 
    page_icon="₿"
)

# Titre principal avec style
st.title("₿ Contexte & Histoire Bitcoin : Comprendre la Révolution")

# Introduction engageante
st.markdown("""
## 🎯 Pourquoi Bitcoin Révolutionne la Finance Mondiale ?

Bienvenue dans cette exploration complète de **Bitcoin**, la première cryptomonnaie décentralisée qui transforme 
notre compréhension de l'argent, de la finance et de la propriété digitale.

Cette page vous guidera à travers :
- 🔗 **La révolution blockchain** et ses implications mondiales
- ₿ **L'unicité de Bitcoin** comme actif numérique  
- 📈 **Les cycles historiques** et leurs enseignements
- 👥 **L'évolution de l'adoption** par différents acteurs
- 🌍 **Le contexte actuel** et les perspectives d'avenir
- 💰 **La stratégie DCA** pour investir sereinement

---
""")

# Section 1 : La Blockchain - Plus qu'une simple technologie
st.header("🔗 La Blockchain : Une Révolution Silencieuse mais Profonde")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    ### 🏗️ Qu'est-ce que la Blockchain ?
    
    La **blockchain** n'est pas qu'une simple base de données. C'est un **paradigme révolutionnaire** qui résout 
    pour la première fois dans l'histoire numérique le problème de la **double dépense** sans autorité centrale.
    
    #### 🔍 Les Piliers Fondamentaux
    
    **1. 🔒 Immutabilité**
    - Chaque transaction est gravée dans la pierre numérique
    - Impossible de falsifier l'historique sans consensus massif
    - Transparence totale des échanges
    
    **2. 🌐 Décentralisation** 
    - Aucun point de défaillance unique
    - Résistance à la censure gouvernementale
    - Fonctionnement 24h/24, 7j/7 sans interruption
    
    **3. 🤝 Trustless (Sans Confiance)**
    - Plus besoin de faire confiance à un tiers
    - Les règles sont écrites dans le code
    - Vérification cryptographique automatique
    """)

with col2:
    st.info("""
    💡 **Le Saviez-vous ?**
    
    Bitcoin fonctionne depuis **16 ans** 
    sans interruption, sans gouvernement, 
    sans PDG, et sans siège social.
    
    **Uptime : 99.98%** 🚀
    """)
    
    st.success("""
    🎯 **Impact Concret**
    
    - **2.3 milliards** de personnes sans compte bancaire peuvent maintenant épargner
    - **Transferts internationaux** en 10 min vs 3-5 jours bancaires  
    - **Frais réduits** : ~1$ vs 15-50$ pour un virement international
    """)

# Tableau des bénéfices par acteur
st.subheader("🌍 Impact Transformationnel par Secteur")

impact_data = {
    "Acteur": ["👤 Particuliers", "🏢 Entreprises", "🏛️ États", "🌐 Économie Globale"],
    "Valeur Ajoutée Principale": [
        "Protection contre inflation, liberté financière",
        "Paiements internationaux instantanés, réduction des coûts",
        "Monnaie numérique souveraine, lutte anti-blanchiment", 
        "Nouvelle réserve de valeur, inclusion financière"
    ],
    "Impact Chiffré": [
        "Épargne préservée des dévaluations",
        "Économies de 40-60% sur les virements",
        "CBDC en développement dans 130+ pays",
        "1.7% du PIB mondial (capitalisation BTC)"
    ]
}

df_impact = pd.DataFrame(impact_data)
st.dataframe(df_impact, use_container_width=True, hide_index=True)

st.markdown("""
🔎 **[Vidéo simple (2 min) : Comment fonctionne la blockchain ?](https://www.youtube.com/watch?v=SSo_EIwHSd4)**

---
""")

# Section 2 : Bitcoin, l'or numérique
st.header("₿ Bitcoin : L'Or Numérique du 21ème Siècle")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    ### 🏆 Pourquoi Bitcoin est Unique
    
    **Bitcoin n'est pas "juste une autre crypto"**. C'est le seul actif qui combine :
    
    **🔥 Rareté Absolue**
    - **21 millions d'unités maximum** (vs impression monétaire infinie)
    - Plus rare que l'or : nouveaux bitcoins < nouvel or extrait
    - **Déflationnaire** : offre diminue avec le temps
    
    **🌐 Propriétés Monétaires Parfaites**
    - **Divisible** : jusqu'à 8 décimales (100 millions de satoshis)
    - **Portable** : transfert mondial en quelques minutes
    - **Durable** : existe tant qu'internet existe
    - **Vérifiable** : authenticité prouvable cryptographiquement
    
    **⚡ Réseau le Plus Sécurisé au Monde**
    - **Hash rate** : 500+ ExaHash/s (puissance de calcul)
    - Plus sécurisé que les systèmes bancaires traditionnels
    - **Jamais hacké** en 16 ans d'existence
    """)

with col2:
    st.markdown("""
    ### 📊 Performance Historique Exceptionnelle
    
    **Meilleur actif de la dernière décennie :**
    
    - **2014-2024 : +6,000%** (vs +180% S&P500)
    - **Volatilité en baisse** : de 200% à 60% annuel
    - **Corrélation faible** avec actions traditionnelles
    
    **🏅 Records de Résilience**
    - ✅ Survécu à 4 "morts" prédites par les médias
    - ✅ Résisté aux interdictions (Chine, Inde, etc.)
    - ✅ Prospéré malgré 6 crashs de -80%+
    
    **🔄 Cycle d'Adoption**
    - **Phase 1** : Innovateurs (2009-2012)
    - **Phase 2** : Early adopters (2013-2020) 
    - **Phase 3** : Early majority (2021-2025) ← **Nous sommes ici**
    - **Phase 4** : Late majority (2026-2030)
    """)

st.info("""
📊 **[Comparatif visuel : Bitcoin vs Or vs Immobilier](https://blockdata.tech/research/bitcoin-vs-gold-vs-real-estate)**

💎 *Bitcoin surperforme tous les actifs traditionnels sur 10+ ans*
""")

st.markdown("---")

# Section 3 : Les Cycles Bitcoin
st.header("📈 Les Grands Cycles Bitcoin : Comprendre les Patterns")

st.markdown("""
### 🔄 La Mécanique des Cycles de 4 Ans

Bitcoin suit des **cycles prévisibles** liés au **halving**, un événement programmé qui divise par 2 
la récompense des mineurs tous les 4 ans, créant une **rareté croissante**.
""")

# Graphique des cycles (simulation)
cycle_data = {
    "Cycle": ["2012-2016", "2016-2020", "2020-2024", "2024-2028*"],
    "Halving": ["Nov 2012", "Juil 2016", "Mai 2020", "Avr 2024"],
    "Prix Bas": ["$2", "$164", "$3,200", "$15,500"],
    "Prix Haut": ["$1,163", "$20,089", "$69,044", "?"],
    "Multiplicateur": ["580x", "122x", "22x", "?"],
    "Chute Max": ["-93%", "-84%", "-77%", "-70%*"]
}

df_cycles = pd.DataFrame(cycle_data)

st.subheader("🏔️ Historique des Cycles Bitcoin")
st.dataframe(df_cycles, use_container_width=True, hide_index=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    #### 🧭 Anatomie d'un Cycle Type
    
    **📅 Phase 1 : Accumulation (12-18 mois)**
    - Prix stagnant, médias silencieux
    - Institutions accumulent discrètement
    - Indicateurs on-chain bullish
    
    **🚀 Phase 2 : Bull Run (6-12 mois)**  
    - Explosion des prix (+1000%+)
    - FOMO médiatique et grand public
    - "Cette fois c'est différent"
    
    **💥 Phase 3 : Correction (3-6 mois)**
    - Chute rapide de -70% à -85%
    - Panique, capitulation, "Bitcoin is dead"
    - Retour aux fondamentaux
    
    **🔄 Phase 4 : Reconstruction (12-24 mois)**
    - Base solide, développement technique
    - Préparation du prochain cycle
    - Adoption progressive continue
    """)

with col2:
    st.markdown("""
    #### 📊 Métriques Clés à Surveiller
    
    **🔴 Indicateurs de Sommet**
    - Fear & Greed Index > 90 (Euphorie)
    - MVRV Z-Score > 7 (Surchauffe) 
    - Google Trends "Bitcoin" pic
    
    **🟢 Indicateurs de Fond**
    - Fear & Greed Index < 20 (Peur extrême)
    - Prix sous MM200 (Support long terme)
    - Hash Ribbons (Capitulation mineurs)
    
    **⚖️ Indicateurs Neutres**
    - RSI entre 30-70
    - Prix autour MM200
    - Volumes modérés
    """)

st.warning("""
⚠️ **Important** : Ces cycles ne garantissent pas les performances futures, mais donnent un cadre d'analyse historique.
""")

# Liens vers ressources
st.info("""
📊 **[Graphique interactif de tous les cycles Bitcoin](https://www.blockchaincenter.net/en/bitcoin-cycle-index/)**  
🕰️ **[Courbe logarithmique des cycles BTC (LookIntoBitcoin)](https://www.lookintobitcoin.com/charts/bitcoin-logarithmic-growth-curve/)**
""")

st.markdown("---")

# Section 4 : Évolution de l'adoption
st.header("👥 L'Évolution de l'Adoption : Des Cypherpunks aux Institutions")

st.markdown("""
### 🌊 Les Vagues d'Adoption Successives

L'histoire de Bitcoin se raconte à travers ses différentes **vagues d'adoptants**, chacune apportant 
volume, légitimité et cas d'usage spécifiques.
""")

# Tableau détaillé d'adoption
adoption_data = {
    "Période": ["2009-2012", "2013-2017", "2018-2020", "2021-2024", "2024-2028*"],
    "Acteurs Dominants": [
        "Cypherpunks, Développeurs", 
        "Particuliers, Traders Retail",
        "Crypto-enthousiastes, Early Institutions",
        "Institutions, Entreprises Publiques",
        "États, Fonds Souverains*"
    ],
    "Objectif Principal": [
        "Révolution monétaire",
        "Spéculation, Trading", 
        "Infrastructure, HODLing",
        "Diversification, Hedge inflation",
        "Réserve nationale*"
    ],
    "Volume Estimé": [
        "~$100M", 
        "~$10B",
        "~$200B", 
        "~$1,3T",
        "~$5-10T*"
    ],
    "Événements Clés": [
        "Satoshi, Pizza Day",
        "Mt. Gox, Silk Road",
        "Lightning, Futures CME", 
        "Tesla, ETF, El Salvador",
        "ETF Spot, Régulation*"
    ]
}

df_adoption = pd.DataFrame(adoption_data)
st.dataframe(df_adoption, use_container_width=True, hide_index=True)

# Section focus sur l'adoption institutionnelle
st.subheader("🏛️ L'Adoption Institutionnelle : Le Game Changer")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    **🏢 Entreprises Publiques**
    - **MicroStrategy** : 193K BTC (~$19B)
    - **Tesla** : 9.7K BTC (~$950M)  
    - **Block (Square)** : 8.3K BTC
    - **Marathon** : 26K BTC
    """)

with col2:
    st.markdown("""
    **🏦 Institutions Financières**
    - **BlackRock** : ETF iShares Bitcoin
    - **Fidelity** : ETF Wise Origin Bitcoin
    - **ARK Invest** : ETF 21Shares Bitcoin
    - **Grayscale** : GBTC (conversion ETF)
    """)

with col3:
    st.markdown("""
    **🌍 Adoption Nationale**
    - **El Salvador** : Bitcoin monnaie légale
    - **République Centrafricaine** : Adoption officielle
    - **États-Unis** : ETF Spot approuvés
    - **Europe** : Régulation MiCA
    """)

st.success("""
🎯 **Moment Historique** : Pour la première fois, les **institutions traditionnelles** (banques, assurances, fonds) 
peuvent légalement détenir Bitcoin via les ETF spot approuvés en janvier 2024.
""")

# Lien vers timeline
st.info("""
📈 **[Timeline interactive : adoption de Bitcoin](https://bitcoin.org/en/timeline)**
""")

st.markdown("---")

# Section 5 : Contexte actuel 2025
st.header("🔍 Où en Sommes-nous en 2025 ? Analyse du Contexte Actuel")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    ### ✅ Catalyseurs Positifs Récents
    
    **🏛️ Adoption Institutionnelle Massive**
    - ✅ **ETF Spot approuvés** (BlackRock, Fidelity, etc.)
    - ✅ **70+ milliards $** d'entrées nettes en 2024
    - ✅ **Halving d'avril 2024** accompli avec succès
    - ✅ **MicroStrategy** continue ses achats agressifs
    
    **🌐 Adoption Gouvernementale**
    - ✅ **Trump Pro-Bitcoin** : réserve stratégique US ?
    - ✅ **El Salvador** : 6000+ BTC en réserve
    - ✅ **Régulation claire** : MiCA Europe, cadre US
    
    **⚡ Développements Techniques**
    - ✅ **Lightning Network** : 5000+ nœuds actifs
    - ✅ **Taproot** : smart contracts améliorés
    - ✅ **Ordinals & Inscriptions** : nouveaux cas d'usage
    """)

with col2:
    st.markdown("""
    ### ⚠️ Risques et Défis à Surveiller
    
    **📈 Risques de Marché**
    - ⚠️ **Hausse rapide 2024** : possible correction
    - ⚠️ **Leverage élevé** sur les marchés dérivés
    - ⚠️ **Corrélation** avec tech stocks en période stress
    
    **🏛️ Risques Réglementaires**
    - ⚠️ **Taxation** : évolution des règles fiscales
    - ⚠️ **CBDC** : concurrence des monnaies numériques d'État
    - ⚠️ **Interdictions locales** : toujours possibles
    
    **🌍 Risques Macroéconomiques**  
    - ⚠️ **Récession** : impact sur les actifs risqués
    - ⚠️ **Géopolitique** : tensions US-Chine
    - ⚠️ **Énergie** : débat sur l'empreinte carbone
    """)

# Métriques actuelles importantes
st.subheader("📊 Métriques Clés du Marché Actuel")

metrics_col1, metrics_col2, metrics_col3, metrics_col4 = st.columns(4)

with metrics_col1:
    st.metric(
        "Market Cap Bitcoin",
        "$1.9T+",
        help="Capitalisation totale du réseau Bitcoin"
    )

with metrics_col2:
    st.metric(
        "Supply Circulant", 
        "19.8M BTC",
        "94% miné",
        help="Bitcoins actuellement en circulation sur 21M total"
    )

with metrics_col3:
    st.metric(
        "Hash Rate",
        "500+ EH/s", 
        "ATH",
        help="Puissance de calcul sécurisant le réseau"
    )

with metrics_col4:
    st.metric(
        "Nodes Actifs",
        "17,000+",
        help="Nœuds validant les transactions"
    )

# Ressources d'analyse
st.info("""
📉 **[Analyse technique 2025-2026 (Nicolas Chéron)](https://www.nicolascheron.fr/articles/bitcoin-faut-il-vendre-avant-2026)**  
🔍 **[Glassnode : état on-chain du marché BTC](https://studio.glassnode.com/metrics)**
""")

st.markdown("---")

# Section 6 : Stratégie DCA
st.header("💰 Dollar Cost Averaging : La Stratégie des Gagnants à Long Terme")

st.markdown("""
### 🎯 Pourquoi le DCA est la Stratégie Optimale pour Bitcoin ?

Le **Dollar Cost Averaging** (ou "achat échelonné") consiste à investir un **montant fixe régulièrement** 
(ex: 100€/mois), indépendamment du prix du moment.
""")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    #### 🏆 Avantages Psychologiques et Pratiques
    
    **🧠 Protection Psychologique**
    - ✅ **Élimine l'émotion** : pas de stress sur le timing
    - ✅ **Réduit FOMO** : pas de regrets d'achat
    - ✅ **Discipline forcée** : automatisation de l'épargne
    - ✅ **Sérénité** face aux crashes (-70% moins stressant)
    
    **📊 Avantages Mathématiques**
    - ✅ **Prix moyen optimal** : achète plus en bas, moins en haut
    - ✅ **Réduit volatilité** : lisse les variations de prix  
    - ✅ **Compound effect** : capitalisation dans le temps
    - ✅ **Pas de timing** : ignore les corrections temporaires
    """)

with col2:
    st.markdown("""
    #### 📈 Performance Historique Exceptionnelle
    
    **💎 Résultats DCA Bitcoin (Exemples Réels)**
    
    **Scénario 1 : DCA depuis ATH 2017**
    - 🗓️ **Début** : Décembre 2017 (pire moment !)
    - 💰 **100€/mois** pendant 7 ans
    - 📊 **Résultat** : +187% malgré le départ au pic
    
    **Scénario 2 : DCA depuis 2020**  
    - 🗓️ **Début** : Janvier 2020
    - 💰 **200€/mois** pendant 5 ans
    - 📊 **Résultat** : +312% (12K€ → 49K€)
    
    **Scénario 3 : DCA constant depuis 2013**
    - 🗓️ **Début** : Janvier 2013
    - 💰 **50€/mois** pendant 12 ans  
    - 📊 **Résultat** : +1,847% (7.2K€ → 140K€)
    """)

# Simulation interactive DCA
st.subheader("🧮 Simulateur DCA : Vos Résultats Personnalisés")

st.warning("""
🎯 **Utilisez notre page "Portefeuille"** pour simuler vos propres scénarios DCA avec vos montants réels !
""")

# Exemples de stratégies DCA
st.subheader("🎯 Stratégies DCA Recommandées selon votre Profil")

strategy_data = {
    "Profil": [
        "🐣 Débutant Prudent",
        "💼 Investisseur Régulier", 
        "🚀 Optimiseur Expérimenté",
        "💎 Maximaliste Bitcoin"
    ],
    "Montant Mensuel": [
        "25-50€",
        "100-300€",
        "500-1000€", 
        "1000€+"
    ],
    "Fréquence": [
        "Mensuelle", 
        "Bi-mensuelle",
        "Hebdomadaire",
        "Quotidienne"
    ],
    "Horizon": [
        "3-5 ans",
        "5-10 ans", 
        "10+ ans",
        "20+ ans"
    ],
    "Plateforme": [
        "StackinSat, Relai",
        "Kraken, Coinbase Pro",
        "Binance, Kraken Pro", 
        "Cold Storage direct"
    ]
}

df_strategies = pd.DataFrame(strategy_data)
st.dataframe(df_strategies, use_container_width=True, hide_index=True)

# Ressource DCA 
st.success("""
📈 **[Simulateur DCA sur Bitcoin depuis 2013 (DCA BTC Tool)](https://dcabtc.com/)**

💡 **Exemple réel** : 100€/mois depuis janvier 2017 = plus de **+300%** de performance moyenne, malgré les krachs de 2018 et 2022 !
""")

st.markdown("---")

# Section 7 : Conclusion et Perspectives
st.header("🎯 Conclusion : Bitcoin, un Actif d'Avenir dans un Monde en Mutation")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
    ### 🌟 Pourquoi Bitcoin Aujourd'hui ?
    
    **📅 Timing Historique Unique**
    - Premier cycle avec adoption institutionnelle massive
    - Régulation claire dans les principales économies
    - Infrastructure mature (ETF, custody, exchanges)
    - Network effect en accélération exponentielle
    
    **🛡️ Protection Contre l'Incertitude**
    - Hedge contre débasement monétaire croissant  
    - Diversification face aux tensions géopolitiques
    - Assurance contre défaillance système bancaire
    - Optionalité sur révolution monétaire globale
    """)

with col2:
    st.markdown("""
    ### 🚀 Perspectives 2025-2030
    
    **📊 Catalyseurs Majeurs à Venir**
    - Réserves stratégiques nationales (US, autres ?)
    - Adoption par fonds de pension/assurances
    - Intégration dans systèmes de paiement globaux
    - Innovation Layer 2 (Lightning, sidechains)
    
    **🎯 Objectifs de Prix Potentiels**
    - Parité avec l'or : ~500K$ (x5 actuel)
    - 1% des réserves mondiales : ~1M$ (x10) 
    - Monnaie de réserve partielle : 5M$+ (x50)
    - *Hypothèses basées sur modèles stock-to-flow*
    """)

# Messages clés finaux
st.success("""
✅ **Message Clé** : Bitcoin n'est plus un "pari technologique" mais un **actif financier mature** 
avec 16 ans d'historique, une adoption institutionnelle croissante, et des fondamentaux solides.
""")

st.info("""
🎯 **Stratégie Recommandée** : Ne cherchez pas le "timing parfait". La méthode DCA vous permet de vous exposer 
progressivement, sans stress, et de bénéficier de la tendance haussière long terme de Bitcoin.
""")

# Ressources pour aller plus loin
st.subheader("📚 Ressources pour Approfondir")

st.markdown("""
**🎓 Formation & Guides**
- [Guide Bitcoin pour les débutants (Cryptoast)](https://cryptoast.fr/guide-bitcoin-debutants/)
- [Stratégie long terme Bitcoin (StackinSat)](https://www.stackinsat.com/strategie-dca-bitcoin/)

**📊 Outils d'Analyse Avancés** 
- [LookIntoBitcoin](https://www.lookintobitcoin.com/) - Métriques on-chain
- [Glassnode Studio](https://studio.glassnode.com/) - Analytics professionnels
- [Bitcoin Magazine](https://bitcoinmagazine.com/) - Actualités et analyses

**🎯 Mise en Pratique**
- Explorez notre page **"Gestionnaire de Portefeuille"** pour simuler vos investissements
- Consultez nos **"Indicateurs Techniques"** pour les signaux d'achat/vente
- Suivez notre **"Guide Stratégie DCA"** pour une approche méthodique
""")

# Avertissement final
st.warning("""
⚠️ **Avertissement Important** : Cette application est un outil **éducatif et d'analyse**, pas un conseiller financier. 

- Bitcoin reste un actif **volatil** avec des risques de perte en capital
- Les performances passées ne garantissent pas les résultats futurs  
- Ne jamais investir plus que ce que vous pouvez vous permettre de perdre
- Toujours faire ses propres recherches avant tout investissement

**DYOR** (Do Your Own Research) 🔍
""")

# Footer avec style
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-style: italic;">
🚀 Explorez maintenant les autres pages de CryptoViz pour approfondir votre analyse de Bitcoin ! 📊
</div>
""", unsafe_allow_html=True)

# CSS pour améliorer l'apparence
st.markdown("""
<style>
.big-font {
    font-size: 1.2em;
    font-weight: bold;
}

.highlight-box {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #ff6b35;
    margin: 1rem 0;
}

.metric-container {
    text-align: center;
    padding: 0.5rem;
}
</style>
""", unsafe_allow_html=True)