import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="CryptoViz - Analyse Bitcoin", 
    layout="wide", 
    page_icon="₿"
)

# Page d'accueil élégante
st.title("₿ CryptoViz - Plateforme d'Analyse Bitcoin")

st.markdown("""
## 🎯 Bienvenue dans CryptoViz

**CryptoViz** est votre plateforme complète d'analyse et d'investissement Bitcoin, conçue pour vous accompagner 
dans vos décisions d'investissement avec des données fiables et des outils professionnels.

---

### 📊 **Explorez nos Analyses Avancées**

Utilisez le **menu de navigation** à gauche pour accéder à nos différents outils d'analyse :

""")

# Organisation en colonnes pour une présentation claire
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    #### 📚 **Éducation & Stratégie**
    
    **₿ Contexte Histoire Bitcoin**
    - Histoire et révolution blockchain
    - Cycles et phases de marché
    - Adoption institutionnelle
    
    **📈 Explication Stratégie**
    - Guide complet DCA (Dollar Cost Averaging)
    - Stratégie 5 ans minimum
    - Simulation et calculs
    
    #### 📊 **Indicateurs Techniques**
    
    **📈 Indicateurs Macroéconomiques**
    - Taux directeur Fed (Federal Funds Rate)
    - Indice des prix à la consommation (CPI)
    - Indice global des matières premières
    
    **📊 Indicateurs Techniques**
    - MVRV Z-Score avec Rainbow Chart
    - Moyennes mobiles et RSI
    - Signaux d'achat/vente
    """)

with col2:
    st.markdown("""
    #### 🔗 **Analyse On-Chain**
    
    **🔗 Indicateurs On Chain**
    - Adresses actives Bitcoin
    - Volume on-chain et hashrate
    - Nombre de transactions
    
    **😨 Sentiment Marché**
    - Fear & Greed Index avec Rainbow Chart
    - Social Index et sentiment général
    - Données téléchargeables
    
    #### 🎯 **Outils Pratiques**
    
    **💼 Portefeuille**
    - Gestionnaire de portefeuille Bitcoin
    - Calcul P&L et ROI en temps réel
    - Simulation et analyse de performance
    
    **🤖 Recommandations**
    - Prédictions ML (J+1, J+7, J+30)
    - Recommandations DCA intelligentes
    - Signaux basés sur l'IA
    """)

# Section d'aide
st.markdown("---")

st.info("""
### 🚀 **Comment Commencer ?**

1. **📚 Débutant ?** → Commencez par **"Contexte Histoire Bitcoin"** puis **"Explication Stratégie"**
2. **📊 Analyste ?** → Consultez les **"Indicateurs Techniques"** et **"Indicateurs On Chain"**  
3. **💼 Investisseur ?** → Utilisez le **"Portefeuille"** et les **"Recommandations"**
4. **🎯 Tous niveaux ?** → Suivez le **"Sentiment Marché"** pour le timing

**Sélectionnez une page dans le menu de gauche pour commencer votre analyse !** ⬅️
""")

# Footer avec informations importantes
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("""
    **🎯 Données en Temps Réel**
    - Prix Bitcoin live
    - Indicateurs actualisés
    - APIs professionnelles
    """)

with col2:
    st.info("""
    **🔒 Sécurité & Confidentialité**
    - Pas de stockage de données personnelles
    - Calculs locaux
    - Open source
    """)

with col3:
    st.warning("""
    **⚠️ Avertissement**
    - Outil éducatif uniquement
    - Pas de conseil financier
    - DYOR (Do Your Own Research)
    """)

# CSS pour améliorer l'apparence
st.markdown("""
<style>
.main-header {
    text-align: center;
    padding: 2rem 0;
    background: linear-gradient(90deg, #ff6b35, #f7931e);
    border-radius: 10px;
    margin-bottom: 2rem;
}

.feature-box {
    padding: 1rem;
    border-radius: 8px;
    margin: 0.5rem 0;
    border-left: 4px solid #ff6b35;
}

.highlight {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 8px;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)
