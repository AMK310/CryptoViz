import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import os

# Configuration de la page
st.set_page_config(layout="wide", page_title="Feedback Utilisateur", page_icon="💬")

# Initialisation du session state
if 'feedback_submitted' not in st.session_state:
    st.session_state.feedback_submitted = False

if 'show_results' not in st.session_state:
    st.session_state.show_results = False

# Fonctions utilitaires
def save_feedback_to_file(feedback_data):
    """Sauvegarde le feedback dans un fichier JSON local"""
    feedback_file = "feedback_data.json"
    
    # Charger les feedbacks existants
    if os.path.exists(feedback_file):
        try:
            with open(feedback_file, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        except:
            existing_data = []
    else:
        existing_data = []
    
    # Ajouter le nouveau feedback
    feedback_data['timestamp'] = datetime.now().isoformat()
    feedback_data['id'] = len(existing_data) + 1
    existing_data.append(feedback_data)
    
    # Sauvegarder
    try:
        with open(feedback_file, 'w', encoding='utf-8') as f:
            json.dump(existing_data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        st.error(f"Erreur lors de la sauvegarde : {e}")
        return False

def load_feedback_data():
    """Charge les données de feedback depuis le fichier"""
    feedback_file = "feedback_data.json"
    if os.path.exists(feedback_file):
        try:
            with open(feedback_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

# Titre principal
st.title("💬 Centre de Feedback CryptoViz")

st.markdown("""
## 🎯 Votre Opinion Compte !

Aidez-nous à améliorer **CryptoViz** en partageant votre expérience. Vos retours sont essentiels pour 
développer les fonctionnalités qui vous sont vraiment utiles.

**Temps estimé** : 3-5 minutes ⏱️
""")

# Navigation entre formulaire et résultats
col1, col2 = st.columns([1, 1])

with col1:
    if st.button("📝 Donner mon Feedback", type="primary"):
        st.session_state.show_results = False

with col2:
    if st.button("📊 Voir les Résultats"):
        st.session_state.show_results = True

# Section principale
if not st.session_state.show_results:
    # FORMULAIRE DE FEEDBACK
    st.markdown("---")
    st.header("📝 Formulaire de Feedback")
    
    if not st.session_state.feedback_submitted:
        with st.form("feedback_form"):
            st.subheader("🌟 Évaluation Générale")
            
            # Satisfaction générale
            satisfaction_generale = st.select_slider(
                "Quel est votre niveau de satisfaction général avec CryptoViz ?",
                options=["Pas du tout satisfait", "Peu satisfait", "Neutre", "Satisfait", "Très satisfait"],
                value="Satisfait",
                help="Évaluez votre expérience globale avec l'application"
            )
            
            # Probabilité de recommandation (NPS)
            nps_score = st.slider(
                "Quelle est la probabilité que vous recommandiez CryptoViz à un ami ? (0-10)",
                min_value=0,
                max_value=10,
                value=7,
                help="0 = Pas du tout probable, 10 = Extrêmement probable"
            )
            
            st.markdown("---")
            st.subheader("📊 Évaluation des Pages")
            
            # Évaluation des différentes pages
            col1, col2 = st.columns(2)
            
            with col1:
                dashboard_rating = st.radio(
                    "📈 Page Dashboard",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
                
                macro_rating = st.radio(
                    "🌍 Indicateurs Macroéconomiques",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
                
                technique_rating = st.radio(
                    "📊 Indicateurs Techniques",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
                
                onchain_rating = st.radio(
                    "⛓️ Indicateurs On-Chain",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
            
            with col2:
                sentiment_rating = st.radio(
                    "😨 Sentiment Marché",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
                
                portfolio_rating = st.radio(
                    "💼 Portefeuille",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
                
                recommendations_rating = st.radio(
                    "🤖 Recommandations ML",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
                
                strategy_rating = st.radio(
                    "💰 Stratégie DCA",
                    ["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
                    index=3,
                    horizontal=True
                )
            
            st.markdown("---")
            st.subheader("🧠 Compréhension et Utilité")
            
            # Questions sur la compréhension
            understanding = st.radio(
                "Les signaux d'achat/vente sont-ils clairs pour vous ?",
                ["Très clairs", "Plutôt clairs", "Moyennement clairs", "Peu clairs", "Pas clairs du tout"],
                index=1
            )
            
            usefulness = st.multiselect(
                "Quelles fonctionnalités trouvez-vous les plus utiles ? (plusieurs choix possibles)",
                [
                    "Prédictions ML Bitcoin",
                    "Indicateurs techniques (RSI, MVRV, etc.)",
                    "Sentiment de marché",
                    "Gestionnaire de portefeuille",
                    "Guide stratégie DCA",
                    "Données macroéconomiques",
                    "Indicateurs on-chain",
                    "Export des données",
                    "Graphiques interactifs"
                ],
                default=["Prédictions ML Bitcoin", "Gestionnaire de portefeuille"]
            )
            
            missing_features = st.multiselect(
                "Quelles fonctionnalités aimeriez-vous voir ajoutées ?",
                [
                    "Alertes prix/indicateurs",
                    "Analyse d'autres cryptomonnaies",
                    "Backtesting de stratégies",
                    "Intégration d'exchanges",
                    "Mode sombre/clair",
                    "Application mobile",
                    "API publique",
                    "Communauté/Forum",
                    "Formations/Tutoriels",
                    "Notifications push"
                ]
            )
            
            st.markdown("---")
            st.subheader("💡 Vos Commentaires")
            
            # Zone de commentaires libre
            general_feedback = st.text_area(
                "Commentaires généraux et suggestions d'amélioration",
                placeholder="Partagez vos idées, remarques, ou suggestions pour améliorer CryptoViz...",
                height=100
            )
            
            technical_issues = st.text_area(
                "Problèmes techniques rencontrés (optionnel)",
                placeholder="Décrivez tout bug, lenteur, ou problème technique que vous avez rencontré...",
                height=80
            )
            
            st.markdown("---")
            st.subheader("👤 Profil Utilisateur (Optionnel)")
            
            col1, col2 = st.columns(2)
            
            with col1:
                experience_level = st.selectbox(
                    "Votre niveau d'expérience avec Bitcoin",
                    ["Débutant", "Intermédiaire", "Avancé", "Expert"],
                    index=1
                )
                
                investment_horizon = st.selectbox(
                    "Votre horizon d'investissement",
                    ["Court terme (< 1 an)", "Moyen terme (1-3 ans)", "Long terme (3-5 ans)", "Très long terme (> 5 ans)"],
                    index=2
                )
            
            with col2:
                usage_frequency = st.selectbox(
                    "Fréquence d'utilisation de CryptoViz",
                    ["Première fois", "Occasionnelle", "Hebdomadaire", "Quotidienne"],
                    index=2
                )
                
                primary_goal = st.selectbox(
                    "Objectif principal d'utilisation",
                    ["Recherche d'information", "Aide à la décision d'achat", "Suivi de portefeuille", "Apprentissage", "Analyse technique"],
                    index=1
                )
            
            # Bouton de soumission
            submitted = st.form_submit_button("🚀 Envoyer mon Feedback", type="primary")
            
            if submitted:
                # Conversion des ratings en scores numériques
                def rating_to_score(rating):
                    return len(rating)
                
                # Préparation des données
                feedback_data = {
                    "satisfaction_generale": satisfaction_generale,
                    "nps_score": nps_score,
                    "ratings": {
                        "dashboard": rating_to_score(dashboard_rating),
                        "macro": rating_to_score(macro_rating),
                        "technique": rating_to_score(technique_rating),
                        "onchain": rating_to_score(onchain_rating),
                        "sentiment": rating_to_score(sentiment_rating),
                        "portfolio": rating_to_score(portfolio_rating),
                        "recommendations": rating_to_score(recommendations_rating),
                        "strategy": rating_to_score(strategy_rating)
                    },
                    "understanding": understanding,
                    "useful_features": usefulness,
                    "missing_features": missing_features,
                    "general_feedback": general_feedback,
                    "technical_issues": technical_issues,
                    "user_profile": {
                        "experience_level": experience_level,
                        "investment_horizon": investment_horizon,
                        "usage_frequency": usage_frequency,
                        "primary_goal": primary_goal
                    }
                }
                
                # Sauvegarde
                if save_feedback_to_file(feedback_data):
                    st.session_state.feedback_submitted = True
                    st.success("🎉 Merci ! Votre feedback a été enregistré avec succès.")
                    st.balloons()
                    st.rerun()
    
    else:
        # Message de confirmation
        st.success("✅ **Feedback envoyé avec succès !**")
        st.markdown("""
        🙏 **Merci beaucoup** pour avoir pris le temps de partager votre expérience avec CryptoViz.
        
        Votre feedback est précieux pour nous aider à :
        - 🔧 Corriger les problèmes identifiés
        - ✨ Améliorer les fonctionnalités existantes  
        - 🚀 Développer de nouvelles fonctionnalités
        - 📚 Créer de meilleurs guides et explications
        
        **L'équipe CryptoViz** 💙
        """)
        
        if st.button("📝 Donner un autre feedback"):
            st.session_state.feedback_submitted = False
            st.rerun()

else:
    # SECTION RÉSULTATS ET STATISTIQUES
    st.markdown("---")
    st.header("📊 Résultats des Feedbacks")
    
    feedback_data = load_feedback_data()
    
    if not feedback_data:
        st.info("Aucun feedback collecté pour le moment. Soyez le premier à donner votre avis !")
    else:
        st.success(f"📈 **{len(feedback_data)} feedback(s)** collecté(s) au total")
        
        # Convertir en DataFrame pour l'analyse
        df = pd.DataFrame(feedback_data)
        
        # Métriques générales
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            avg_nps = df['nps_score'].mean()
            st.metric("Score NPS Moyen", f"{avg_nps:.1f}/10")
        
        with col2:
            satisfaction_counts = df['satisfaction_generale'].value_counts()
            most_common = satisfaction_counts.index[0] if len(satisfaction_counts) > 0 else "N/A"
            st.metric("Satisfaction Dominante", most_common)
        
        with col3:
            recent_feedback = df[df['timestamp'] >= (datetime.now() - timedelta(days=7)).isoformat()]
            st.metric("Feedbacks (7 derniers jours)", len(recent_feedback))
        
        with col4:
            if 'user_profile' in df.columns:
                experience_levels = [profile.get('experience_level', 'Inconnu') for profile in df['user_profile']]
                exp_df = pd.Series(experience_levels).value_counts()
                most_common_exp = exp_df.index[0] if len(exp_df) > 0 else "N/A"
                st.metric("Niveau Dominant", most_common_exp)
        
        # Graphique de satisfaction
        if len(feedback_data) > 0:
            satisfaction_counts = df['satisfaction_generale'].value_counts()
            
            fig_satisfaction = px.pie(
                values=satisfaction_counts.values,
                names=satisfaction_counts.index,
                title="Répartition de la Satisfaction Générale",
                color_discrete_map={
                    'Très satisfait': '#2E8B57',
                    'Satisfait': '#90EE90',
                    'Neutre': '#FFD700',
                    'Peu satisfait': '#FFA500',
                    'Pas du tout satisfait': '#FF6347'
                }
            )
            st.plotly_chart(fig_satisfaction, use_container_width=True)
        
        # Graphique des notes par page
        st.subheader("📊 Notes Moyennes par Page")
        
        if 'ratings' in df.columns:
            ratings_data = []
            for _, row in df.iterrows():
                for page, score in row['ratings'].items():
                    ratings_data.append({'Page': page, 'Score': score})
            
            if ratings_data:
                ratings_df = pd.DataFrame(ratings_data)
                avg_ratings = ratings_df.groupby('Page')['Score'].mean().sort_values(ascending=False)
                
                fig_ratings = px.bar(
                    x=avg_ratings.values,
                    y=avg_ratings.index,
                    orientation='h',
                    title="Notes Moyennes par Page (sur 5)",
                    labels={'x': 'Note Moyenne', 'y': 'Page'}
                )
                fig_ratings.update_layout(height=400)
                st.plotly_chart(fig_ratings, use_container_width=True)
        
        # Fonctionnalités les plus utiles
        st.subheader("⭐ Fonctionnalités les Plus Appréciées")
        
        all_useful_features = []
        for feedback in feedback_data:
            if 'useful_features' in feedback:
                all_useful_features.extend(feedback['useful_features'])
        
        if all_useful_features:
            useful_counts = pd.Series(all_useful_features).value_counts().head(10)
            
            fig_useful = px.bar(
                x=useful_counts.values,
                y=useful_counts.index,
                orientation='h',
                title="Top 10 des Fonctionnalités les Plus Utiles",
                labels={'x': 'Nombre de mentions', 'y': 'Fonctionnalité'}
            )
            fig_useful.update_layout(height=400)
            st.plotly_chart(fig_useful, use_container_width=True)
        
        # Fonctionnalités demandées
        st.subheader("🚀 Nouvelles Fonctionnalités Demandées")
        
        all_missing_features = []
        for feedback in feedback_data:
            if 'missing_features' in feedback:
                all_missing_features.extend(feedback['missing_features'])
        
        if all_missing_features:
            missing_counts = pd.Series(all_missing_features).value_counts().head(10)
            
            fig_missing = px.bar(
                x=missing_counts.values,
                y=missing_counts.index,
                orientation='h',
                title="Top 10 des Fonctionnalités Demandées",
                labels={'x': 'Nombre de demandes', 'y': 'Fonctionnalité'},
                color=missing_counts.values,
                color_continuous_scale='Viridis'
            )
            fig_missing.update_layout(height=400)
            st.plotly_chart(fig_missing, use_container_width=True)
        
        # Commentaires récents
        st.subheader("💬 Commentaires Récents")
        
        recent_feedback = sorted(feedback_data, key=lambda x: x['timestamp'], reverse=True)[:5]
        
        for i, feedback in enumerate(recent_feedback):
            if feedback.get('general_feedback'):
                with st.expander(f"💭 Commentaire #{i+1} - {feedback['timestamp'][:10]}"):
                    st.write(f"**Satisfaction:** {feedback['satisfaction_generale']}")
                    st.write(f"**NPS:** {feedback['nps_score']}/10")
                    st.write(f"**Commentaire:** {feedback['general_feedback']}")
                    if feedback.get('technical_issues'):
                        st.write(f"**Problème technique:** {feedback['technical_issues']}")
        
        # Export des données
        if st.button("📥 Exporter les Feedbacks"):
            # Créer un CSV des feedbacks
            export_data = []
            for feedback in feedback_data:
                row = {
                    'timestamp': feedback['timestamp'],
                    'satisfaction_generale': feedback['satisfaction_generale'],
                    'nps_score': feedback['nps_score'],
                    'understanding': feedback['understanding'],
                    'general_feedback': feedback.get('general_feedback', ''),
                    'technical_issues': feedback.get('technical_issues', ''),
                }
                
                # Ajouter les ratings
                if 'ratings' in feedback:
                    for page, score in feedback['ratings'].items():
                        row[f'rating_{page}'] = score
                
                # Ajouter le profil utilisateur
                if 'user_profile' in feedback:
                    for key, value in feedback['user_profile'].items():
                        row[f'profile_{key}'] = value
                
                export_data.append(row)
            
            if export_data:
                export_df = pd.DataFrame(export_data)
                csv = export_df.to_csv(index=False)
                st.download_button(
                    label="💾 Télécharger CSV",
                    data=csv,
                    file_name=f"cryptoviz_feedback_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv"
                )

# Footer
st.markdown("---")
st.markdown("""
### 🤝 Pourquoi Votre Feedback est Important

Votre opinion nous aide à :
- **🎯 Prioriser** les développements futurs
- **🔧 Corriger** les problèmes rapidement  
- **📚 Améliorer** la documentation et les explications
- **✨ Innover** avec de nouvelles fonctionnalités utiles

**Ensemble, construisons le meilleur outil d'analyse Bitcoin !** 🚀

---

💡 **Suggestion ?** N'hésitez pas à être spécifique dans vos commentaires. 
Plus votre feedback est détaillé, plus nous pouvons agir efficacement.
""")

# CSS pour améliorer l'apparence
st.markdown("""
<style>
.feedback-card {
    background-color: #f8f9fa;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #007bff;
    margin: 1rem 0;
}

.metric-container {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)
