FROM python:3.9-alpine

WORKDIR /opt/dagster/app/dagster_project

# Installer les dépendances système nécessaires pour psycopg2 (exemple pour Alpine)
# Ces paquets sont nécessaires pour compiler les dépendances Python
RUN apk add --no-cache gcc musl-dev postgresql-dev

# INSTALLER CURL
RUN apk add --no-cache curl

# Copier le fichier requirements.txt avant d'installer les dépendances
# Cela permet de mettre en cache la couche d'installation des dépendances
COPY platform_dagster/requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt \
    && apk del gcc musl-dev postgresql-dev

COPY platform_dagster/assets ./assets
COPY platform_dagster/resources.py .
COPY platform_dagster/definitions.py .
COPY platform_dagster/get_latest_metrics.py .

# Exposer le port de Dagit (Dagster UI)
EXPOSE 3000

# Commande par défaut pour Dagit (peut être remplacée par docker-compose command)
CMD ["dagster", "dev", "-f", "definitions.py", "-h", "0.0.0.0", "-p", "3000"]