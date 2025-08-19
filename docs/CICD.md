# 🚀 CI/CD Pipeline - CryptoViz

Guide complet du pipeline CI/CD GitLab pour CryptoViz.

## 📋 Vue d'ensemble

Le pipeline CI/CD de CryptoViz automatise :
- ✅ **Tests de qualité** : Lint, tests unitaires, sécurité
- 🏗️ **Construction** : Images Docker pour tous les services
- 🚀 **Déploiement** : Staging et production automatisés
- 📊 **Monitoring** : Surveillance post-déploiement

## 🔄 Stages du Pipeline

### 1. 🧹 LINT - Qualité du code
- **Black** : Formatage du code
- **isort** : Organisation des imports
- **flake8** : Analyse statique
- **pylint** : Analyse approfondie
- **hadolint** : Validation Dockerfiles

### 2. 🧪 TEST - Tests automatisés
- **Tests unitaires** : Avec couverture de code
- **Tests d'intégration** : Services Docker
- **Base de données** : PostgreSQL de test

### 3. 🏗️ BUILD - Construction
- **Images Docker** : Streamlit, Backend, Dagster
- **Registry** : Stockage dans GitLab Registry
- **Tagging** : Par commit SHA et latest

### 4. 🔒 SECURITY - Sécurité
- **Trivy** : Scan de vulnérabilités
- **GitLeaks** : Détection de secrets
- **Images** : Analyse des containers

### 5. 🚀 DEPLOY - Déploiement
- **Staging** : Déploiement automatique sur `develop`
- **Production** : Déploiement manuel sur `main`
- **Health checks** : Validation post-déploiement

### 6. 📊 MONITORING - Surveillance
- **Grafana/Prometheus** : Métriques en temps réel
- **Alerts** : Notifications Slack
- **Cleanup** : Nettoyage automatique

## 🎯 Variables à configurer

### Variables GitLab CI/CD
Dans **Settings > CI/CD > Variables** :

| Variable | Description | Exemple |
|----------|-------------|---------|
| `CI_REGISTRY` | Registry GitLab | `registry.gitlab.com` |
| `CI_REGISTRY_USER` | Utilisateur registry | `gitlab-ci-token` |
| `CI_REGISTRY_PASSWORD` | Token registry | `$CI_JOB_TOKEN` |
| `SLACK_WEBHOOK_URL` | Webhook Slack (opt.) | `https://hooks.slack.com/...` |
| `POSTGRES_PASSWORD` | Mot de passe prod | `secure_password_123` |

### Variables d'environnement

```yaml
# .env.staging
ENV=staging
ETL_POSTGRESQL_DB_HOST=postgres-staging
ETL_POSTGRESQL_DB_NAME=cryptoviz_staging

# .env.production  
ENV=production
ETL_POSTGRESQL_DB_HOST=postgres-prod
ETL_POSTGRESQL_DB_NAME=cryptoviz_prod
```

## 🔧 Configuration locale

### Prérequis développeur
```bash
# Outils de qualité
pip install black isort flake8 pylint

# Hooks pre-commit (optionnel)
pip install pre-commit
pre-commit install
```

### Tests en local
```bash
# Formatage automatique
black backend/ front_end_streamlit_app/
isort backend/ front_end_streamlit_app/

# Vérifications
flake8 backend/ front_end_streamlit_app/
pylint backend/

# Tests complets
python tests/run_tests_working.py
```

## 🚀 Workflow de développement

### 1. Développement
```bash
# Créer une branche feature
git checkout -b feature/nouvelle-fonctionnalite

# Développer et committer
git add .
git commit -m "feat: nouvelle fonctionnalité"

# Push et créer MR
git push origin feature/nouvelle-fonctionnalite
```

### 2. Merge Request
- ✅ **Tests automatiques** : Lint + tests unitaires
- 👥 **Code review** : Validation par l'équipe
- 🔒 **Sécurité** : Scan des vulnérabilités

### 3. Déploiement
```bash
# Merge vers develop → Staging automatique
git checkout develop
git merge feature/nouvelle-fonctionnalite

# Merge vers main → Production manuelle
git checkout main
git merge develop
```

## 📊 Métriques et monitoring

### Couverture de code
- **Objectif** : > 80%
- **Rapport** : Disponible dans les artifacts
- **Badge** : Affiché dans GitLab

### Performance des tests
- **Durée max** : < 10 minutes
- **Parallélisation** : Par service
- **Cache** : Dépendances Python

### Déploiements
- **Fréquence** : Multiple par jour
- **Rollback** : < 5 minutes
- **Uptime** : > 99.9%

## 🔧 Dépannage

### Pipeline échoue sur tests
```bash
# Reproduire en local
python tests/run_tests_working.py

# Voir les détails
docker-compose logs
```

### Échec de construction
```bash
# Vérifier Dockerfile
hadolint backend/Dockerfile

# Test de build local
docker build -t test-image backend/
```

### Déploiement bloqué
```bash
# Vérifier les variables
echo $CI_REGISTRY_PASSWORD

# Test de pull manuel
docker pull $CI_REGISTRY_IMAGE/backend:latest
```

## 🎯 Optimisations futures

### Performance
- [ ] **Cache Docker layers** : Réduction temps build
- [ ] **Tests parallèles** : Exécution plus rapide
- [ ] **Artifacts conditionnels** : Économie stockage

### Sécurité
- [ ] **SAST scanning** : Analyse statique avancée
- [ ] **Dependency checking** : Vulnérabilités dépendances
- [ ] **Runtime protection** : Monitoring sécurité

### Monitoring
- [ ] **Métriques business** : KPIs métier
- [ ] **Alertes proactives** : Prédiction pannes
- [ ] **Dashboards temps réel** : Vue opérationnelle

## 🔗 Ressources utiles

- [GitLab CI/CD Documentation](https://docs.gitlab.com/ee/ci/)
- [Docker Best Practices](https://docs.docker.com/develop/best-practices/)
- [Prometheus Monitoring](https://prometheus.io/docs/)
- [Grafana Dashboards](https://grafana.com/docs/)

## 📞 Support

Pour toute question sur le pipeline :
1. **Vérifier les logs** dans GitLab CI/CD
2. **Consulter cette documentation**
3. **Créer une issue** avec les détails d'erreur
