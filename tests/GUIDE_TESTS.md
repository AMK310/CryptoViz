# 🧪 Guide des Tests CryptoViz

## 🚀 Lancement Rapide

```bash
# 1. Créer l'environnement virtuel de test (première fois)
python tests/setup_test_env.py

# 2. Démarrer Docker (requis pour 3/4 tests)
docker-compose up -d

# 3. Lancer tous les tests (format optimisé)
python tests/run_tests_working.py
```

### 🎯 Format de Sortie Optimisé

Le script utilise les options pytest suivantes pour un format propre :
- `--tb=no` : Supprime les traces détaillées d'erreur (sortie claire)
- `-q` : Mode silencieux (quiet) - affichage minimal
- **Résultat** : Sortie claire sans warnings parasites

**Pourquoi ces options ?**
- ✅ **Sortie propre** : Évite les warnings Streamlit/TensorFlow parasites
- ✅ **Lisibilité** : Focus sur les résultats essentiels (✅❌⚠️)
- ✅ **Performance** : Tests plus rapides sans affichage verbeux
- ✅ **CI/CD Ready** : Format idéal pour intégration continue

### 🐍 Environnement Virtuel Dédié

Le projet utilise un environnement virtuel **isolé dans `tests/.venv`** :

**🚀 Configuration automatique :**
```bash
python tests/setup_test_env.py
```

**✅ Avantages :**
- **Isolation** : Dépendances de test séparées du projet principal
- **Propreté** : Pas de pollution de l'environnement principal
- **Performance** : Toutes les dépendances préinstallées
- **Portabilité** : Fonctionne sur Windows, Linux, macOS

**🎯 Activation manuelle :**
```bash
# Windows
tests\activate_test_env.bat

# Unix/Linux/macOS  
source tests/activate_test_env.sh
```

## 📋 Types de Tests

| Test | Fichier | Docker | Description |
|------|---------|--------|-------------|
| 🗄️ **Base de Données** | `test_database.py` | ✅ | PostgreSQL + Data Loader |
| 🔌 **API Backend** | `test_api_real.py` | ✅ | Flask + ML Predictions |
| 🤖 **Modèle ML** | `test_ml_model.py` | ❌ | TensorFlow + Model.h5 |
| 🖥️ **Streamlit** | `test_streamlit_docker.py` | ✅ | Interface + Navigation |

## 🔧 Tests Individuels

### 🚀 Format Optimisé (Recommandé)
```bash
# Sans Docker - Test modèle ML uniquement
python -m pytest tests/test_ml_model.py --tb=no -q

# Avec Docker - Tests spécifiques (format propre)
python -m pytest tests/test_database.py --tb=no -q
python -m pytest tests/test_api_real.py --tb=no -q
python -m pytest tests/test_streamlit_docker.py --tb=no -q
```

### 🔧 Mode Détaillé (Debug)
```bash
# Pour debugging avec traces complètes
python -m pytest tests/test_api_real.py -v -s
python -m pytest tests/test_database.py -v -s --tb=short
```

## 🎯 Résultats Attendus

| Scenario | Commande | Résultat |
|----------|----------|----------|
| 🟢 **Docker ON** | `python tests/run_tests_working.py` | ✅ 4/4 tests réussis |
| 🟡 **Docker OFF** | `python tests/run_tests_working.py` | ⚠️ 3 skippés, 1 réussi (ML) |
| 🔧 **ML seulement** | `pytest tests/test_ml_model.py -v` | ✅ Tests modèle uniquement |

## 🛠️ Dépannage Rapide

| Erreur | Solution |
|--------|----------|
| **"API non accessible"** | `docker-compose restart bitcoin-api` |
| **"BDD non accessible"** | `docker-compose restart cryptoviz_db` |
| **"Modèle non trouvé"** | Vérifier `models/model.h5` existe |
| **"Streamlit lent"** | `docker-compose logs streamlit_app` |

## 📈 Commandes Utiles

```bash
# Diagnostics Docker
docker-compose ps                    # État des services
docker-compose logs bitcoin-api      # Logs API
docker-compose down -v && docker-compose up -d  # Reset complet

# Tests avec options optimisées
pytest tests/ --tb=no -q            # Format propre (recommandé)
pytest tests/ -v --tb=short         # Rapport court avec détails
pytest tests/ -x --tb=no -q         # Arrêt au premier échec (propre)
pytest -k "database" --tb=no -q     # Tests contenant "database"

# Tests par catégorie (avec markers)
pytest -m "api" --tb=no -q          # Tests API uniquement
pytest -m "integration" --tb=no -q  # Tests d'intégration
pytest -m "docker" --tb=no -q       # Tests nécessitant Docker

# Couverture de code
pytest tests/ --cov=backend --cov=front_end_streamlit_app --cov-report=term-missing --tb=no -q
```

---

**💡 Démarrez toujours par `docker-compose up -d` avant les tests !**