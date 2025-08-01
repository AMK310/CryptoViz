# Dockerfile pour l'application Streamlit avec backend Flask intégré
FROM python:3.11-slim

# Variables d'environnement
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app
ENV FLASK_PORT=5000
ENV FLASK_HOST=0.0.0.0

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Créer le répertoire de travail
WORKDIR /app

# Copier les fichiers de requirements et installer les dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY . .

# Créer le répertoire pour les modèles ML
RUN mkdir -p /app/models

# Exposer les ports
EXPOSE 8501 5000

# Créer un script de démarrage qui lance Flask et Streamlit
RUN echo '#!/bin/bash\n\
# Démarrer Flask en arrière-plan\n\
echo "Démarrage du backend Flask..."\n\
python start_backend.py &\n\
FLASK_PID=$!\n\
\n\
# Attendre que Flask soit prêt\n\
echo "Attente du backend Flask..."\n\
sleep 5\n\
\n\
# Démarrer Streamlit\n\
echo "Démarrage de Streamlit..."\n\
streamlit run app.py --server.port=8501 --server.address=0.0.0.0 --server.headless=true\n\
\n\
# Si Streamlit s'\''arrête, arrêter Flask aussi\n\
kill $FLASK_PID 2>/dev/null || true\n\
' > /app/start.sh && chmod +x /app/start.sh

# Healthcheck pour vérifier que les services sont actifs
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health && \
        curl -f http://localhost:5000/health || exit 1

# Commande par défaut
CMD ["/app/start.sh"]