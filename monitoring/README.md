# 📊 CryptoViz Monitoring

Système de monitoring pour CryptoViz utilisant **Prometheus** et **Grafana**.

## 🚀 Démarrage rapide

### Prérequis
- Docker et Docker Compose
- CryptoViz déjà démarré

### Lancement
```bash
# Depuis le répertoire monitoring
cd monitoring
docker-compose up -d

# Vérifier les services
docker-compose ps
```

## 🔗 Accès aux interfaces

| Service | URL | Credentials |
|---------|-----|-------------|
| **Grafana** | http://localhost:3000 | admin / cryptoviz123 |
| **Prometheus** | http://localhost:9090 | - |
| **Node Exporter** | http://localhost:9100 | - |
| **cAdvisor** | http://localhost:8080 | - |

## 📈 Dashboards disponibles

### CryptoViz Overview
- **CPU Usage** : Utilisation processeur
- **Memory Usage** : Utilisation mémoire
- **Services Status** : État des services
- **Container Memory** : Mémoire par container

## 🎯 Métriques collectées

### Système (Node Exporter)
- CPU, Mémoire, Disque
- Réseau, Processus
- Load average

### Containers (cAdvisor)
- Utilisation CPU/Mémoire par container
- I/O réseau et disque
- Statistiques détaillées

### Applications CryptoViz
- API Bitcoin : Temps de réponse, erreurs
- Base de données : Connexions, requêtes
- Streamlit : Sessions, performance

## 🔧 Configuration

### Ajouter une nouvelle métrique
1. Modifier `prometheus/prometheus.yml`
2. Redémarrer : `docker-compose restart prometheus`

### Créer un nouveau dashboard
1. Aller dans Grafana → + → Dashboard
2. Configurer les panels
3. Sauvegarder

## 🛠️ Commandes utiles

```bash
# Voir les logs
docker-compose logs -f grafana
docker-compose logs -f prometheus

# Redémarrer un service
docker-compose restart grafana

# Arrêter le monitoring
docker-compose down

# Arrêter et supprimer les données
docker-compose down -v
```

## 🔍 Dépannage

### Grafana ne se connecte pas à Prometheus
- Vérifier que Prometheus est démarré
- Tester l'URL : http://prometheus:9090

### Pas de métriques CryptoViz
- Vérifier que les services CryptoViz sont démarrés
- Contrôler les noms de containers dans `prometheus.yml`

### Problème de permissions
```bash
# Corriger les permissions Grafana
sudo chown -R 472:472 grafana/
```

## 📊 Métriques personnalisées

Pour ajouter des métriques à votre application Python :

```python
from prometheus_client import Counter, Histogram, generate_latest

# Compteur de requêtes
REQUEST_COUNT = Counter('app_requests_total', 'Total requests')

# Temps de réponse
REQUEST_DURATION = Histogram('app_request_duration_seconds', 'Request duration')

# Endpoint pour Prometheus
@app.route('/metrics')
def metrics():
    return generate_latest()
```

## 🎯 Alertes (TODO)

Configuration future pour :
- Alertes par email/Slack
- Seuils critiques
- Notifications automatiques
