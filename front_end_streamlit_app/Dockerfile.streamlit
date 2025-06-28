# ./front_end_streamlit_app/Dockerfile.streamlit
FROM python:3.9-alpine

WORKDIR /app/streamlit_project

# Copier le fichier requirements.txt
COPY front_end_streamlit_app/requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier tout le code de l'application Streamlit
COPY . .

# Exposer le port par défaut de Streamlit
EXPOSE 8501

# Commande par défaut pour démarrer l'application Streamlit
CMD ["streamlit", "run", "app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]