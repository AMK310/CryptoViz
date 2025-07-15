## Prochaine étape : Intégration complète de Dagster

**Objectif**  
Permettre à l’application Streamlit de déclencher automatiquement la mise à jour des données via Dagster, afin que l’utilisateur puisse rafraîchir les données à la demande et toujours visualiser les informations les plus récentes.

**Pourquoi**  
- Automatiser la collecte et la mise à jour des données sans intervention manuelle.
- Garantir la fraîcheur des données affichées à l’utilisateur.
- Simplifier le workflow : un simple clic dans l’interface Streamlit suffit pour lancer tout le pipeline de données.

**Comment**  
1. Installer Dagster directement sur la VM (hors Docker) pour faciliter l’appel depuis Streamlit.
2. Ajouter un bouton “Rafraîchir les données” dans l’interface Streamlit.
3. Relier ce bouton à un script ou une commande qui lance le pipeline Dagster localement.
4. Mettre à jour la table `update_log` à la fin du pipeline pour enregistrer la date de dernière mise à jour.
5. Afficher dans Streamlit la période couverte par les données, en se basant sur la date de dernière mise à jour.

**Combien de temps prévoir**  
- Installation de Dagster sur la VM : 30 minutes à 1 heure.
- Adaptation du pipeline pour mettre à jour la table `update_log` : 30 minutes.
- Intégration du bouton et de la logique dans Streamlit : 1 à 2 heures.
- Tests et ajustements : 1 heure.

**Total estimé : 2 à 4 heures** pour une première version fonctionnelle.

## Migration et intégration de Dagster sur la VM

### 1. Fichiers à conserver et à ignorer

À conserver dans le dossier `platform_dagster` :
- `assets/` (tous les assets et jobs)
- `definitions.py` (définitions Dagster)
- `get_latest_metrics.py` (logique de récupération/traitement)
- `resources.py` (ressources, connexions, etc.)
- `__init__.py`
- `requirements.txt` (pour installer les dépendances sur la VM)
- `workspace.yaml` (configuration Dagster)

À supprimer ou ignorer :
- `Dockerfile.dagster` (inutile hors Docker)
- `__pycache__/` (fichiers temporaires Python)

### 2. Étapes pour passer sur la VM

1. Copier le dossier `platform_dagster` (sans Dockerfile ni __pycache__) sur la VM.
2. Installer les dépendances sur la VM :
   ```bash
   cd platform_dagster
   pip install -r requirements.txt
   pip install dagster dagster-webserver  # si besoin
   ```
3. Tester le lancement de Dagster localement :
   ```bash
   dagster dev -f definitions.py
   # ou
   dagster webserver -w workspace.yaml
   ```

### 3. Lien avec Streamlit

- Depuis Streamlit, lancer un pipeline/job Dagster en appelant la CLI :
  ```python
  import os
  os.system("dagster job launch -f platform_dagster/definitions.py -j nom_du_job")
  ```
- Après le lancement, Streamlit vérifie la table `update_log` pour savoir quand les données sont à jour, puis recharge et affiche les nouvelles données.

### 4. Conseils
- Tester d’abord le pipeline Dagster en local sur la VM avant de brancher Streamlit.
- Documenter le chemin d’accès et le nom du job pour l’appel depuis Streamlit.
