import streamlit as st

st.set_page_config(layout="wide")
st.title("Feedback utilisateur")

st.header("🧠 Votre compréhension")
st.radio(
    "Comprenez-vous les signaux d'achat proposés dans l'application ?",
    ["Oui, c’est clair", "Non, c’est encore flou", "J’aimerais plus d’explication"]
)
st.text_area("Des remarques ? Suggestions pour améliorer ?")
st.button("Envoyer le feedback") 