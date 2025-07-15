import streamlit as st

st.set_page_config(page_title="Investir dans Bitcoin aujourd'hui", layout="wide")

st.title("\U0001F4B0 Pourquoi investir dans Bitcoin aujourd'hui ?")

# Introduction
st.markdown("""
Bienvenue dans cette application éducative qui vous explique pourquoi Bitcoin mérite une place dans votre portefeuille aujourd'hui. Nous allons explorer :
- Ce qu'est la blockchain et sa valeur
- Le rôle unique de Bitcoin
- Les grandes phases du marché
- La stratégie DCA, idéale pour débuter
""")

# SECTION 1 : Blockchain
st.header("🔗 La blockchain : une révolution silencieuse")
st.markdown("""
La **blockchain** est une base de données distribuée, transparente et inviolable. Elle transforme la façon dont l’information est partagée dans le monde.

| Acteur        | Valeur ajoutée                                         |
|---------------|--------------------------------------------------------|
| **Individu**  | Protection contre l’inflation, indépendance bancaire  |
| **Entreprise**| Traçabilité logistique, paiements internationaux       |
| **État**      | Lutte contre la fraude, future monnaie numérique       |

🔎 [Vidéo simple (2 min) : Comment fonctionne la blockchain ?](https://www.youtube.com/watch?v=SSo_EIwHSd4)
""")

# SECTION 2 : Rôle de Bitcoin
st.header("🟠 Bitcoin : un actif unique dans votre portefeuille")
st.markdown("""
Bitcoin, c’est :

- **Rare** : 21 millions d’unités, jamais plus
- **Décentralisé** : sans banque ni gouvernement
- **Transférable** : 24/7, partout dans le monde
- **Résilient** : +400% sur 4 ans malgré les krachs

📊 [Comparatif visuel : Bitcoin vs Or vs Immobilier](https://blockdata.tech/research/bitcoin-vs-gold-vs-real-estate)
""")

# SECTION 3 : Phases de marché
st.header("📈 Les grands cycles de Bitcoin depuis 2012")
st.markdown("""
Bitcoin évolue par **phases de 4 ans**, souvent liées au “halving”, un événement qui réduit l’offre.

🧭 Chaque cycle suit le schéma :  
→ **Halving** ➝ **Bull Run** ➝ **Crash** ➝ **Reconstruction**

📉 Exemple des 3 derniers cycles :
- 2013 : de 12$ à 1 100$ ➝ -85%
- 2017 : de 650$ à 20 000$ ➝ -84%
- 2021 : de 9 000$ à 69 000$ ➝ -77%

📊 [Graphique interactif de tous les cycles Bitcoin](https://www.blockchaincenter.net/en/bitcoin-cycle-index/)  
🕰️ [Courbe logarithmique des cycles BTC (LookIntoBitcoin)](https://www.lookintobitcoin.com/charts/bitcoin-logarithmic-growth-curve/)
""")

# SECTION 4 : Typologie des investisseurs
st.header("👥 Qui sont les investisseurs ?")
st.markdown("""
| Période          | Acteurs dominants                     | Objectif principal         |
|------------------|----------------------------------------|----------------------------|
| 2009 - 2012      | Cypherpunks, pionniers tech            | Révolution monétaire       |
| 2013 - 2017      | Particuliers, traders                  | Spéculation                |
| 2020 - 2022      | Institutionnels (Tesla, MicroStrategy) | Diversification            |
| 2024 - 2026 ?    | Grand public, États ?                  | Adoption massive ?         |

📈 [Timeline interactive : adoption de Bitcoin](https://bitcoin.org/en/timeline)
""")

# SECTION 5 : Contexte actuel
st.header("🕵️‍♂️ Où en est-on en 2025 ?")
st.markdown("""
✅ **Le halving d’avril 2024 est passé**  
✅ **Les ETFs spot Bitcoin sont lancés (BlackRock, Fidelity)**  
⚠️ **Hausse récente rapide = possible correction en 2025 ?**

📉 [Analyse technique 2025-2026 (Nicolas Chéron)](https://www.nicolascheron.fr/articles/bitcoin-faut-il-vendre-avant-2026)  
🔍 [Glassnode : état on-chain du marché BTC](https://studio.glassnode.com/metrics)
""")

# SECTION 6 : DCA
st.header("💸 DCA : la stratégie la plus sage pour commencer")
st.markdown("""
> **Dollar Cost Averaging** = investir un montant fixe régulièrement (ex : 100€/mois)

### Avantages :
- Protège contre les erreurs de timing
- Rend les krachs moins stressants
- Favorise la discipline

📈 [Simulateur DCA sur Bitcoin depuis 2013 (DCA BTC Tool)](https://dcabtc.com/)

💡 Exemple réel :  
➡️ 100€/mois depuis janvier 2017 = plus de **+300%** de performance moyenne  
➡️ Et ce, malgré les krachs de 2018 et 2022
""")

# SECTION 7 : Conclusion
st.header("✅ Conclusion")
st.markdown("""
Bitcoin est **encore jeune** mais son adoption s’accélère. Il ne faut pas attendre “le bon moment” : il faut **agir avec méthode**.

🎯 La stratégie DCA vous permet de vous exposer progressivement, sans spéculation.

🧠 Pour aller plus loin :
- [Guide Bitcoin pour les débutants (Cryptoast)](https://cryptoast.fr/guide-bitcoin-debutants/)
- [Stratégie long terme Bitcoin (StackinSat)](https://www.stackinsat.com/strategie-dca-bitcoin/)

*Cette application est une simulation pédagogique, pas un conseil financier.*
""")