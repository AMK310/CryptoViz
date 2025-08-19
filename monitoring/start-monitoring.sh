#!/bin/bash

echo "🚀 Démarrage du monitoring CryptoViz"
echo "======================================"

# Vérifier que Docker est disponible
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé"
    exit 1
fi

# Vérifier que CryptoViz est démarré
echo "🔍 Vérification de CryptoViz..."
CRYPTOVIZ_CONTAINERS=$(docker ps --filter "name=cryptoviz" --format "{{.Names}}" | wc -l)

if [ "$CRYPTOVIZ_CONTAINERS" -eq 0 ]; then
    echo "⚠️  Aucun container CryptoViz détecté"
    echo "💡 Démarrez d'abord CryptoViz avec : docker-compose up -d"
    read -p "Continuer quand même ? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "✅ CryptoViz détecté ($CRYPTOVIZ_CONTAINERS containers)"
fi

# Démarrer le monitoring
echo "🚀 Démarrage des services de monitoring..."
cd "$(dirname "$0")"
docker-compose up -d

# Attendre que les services soient prêts
echo "⏳ Attente des services..."
sleep 10

# Vérifier l'état
echo "📊 État des services :"
docker-compose ps

echo ""
echo "✅ Monitoring démarré !"
echo "🌐 Accès Grafana : http://localhost:3000 (admin/cryptoviz123)"
echo "📈 Accès Prometheus : http://localhost:9090"
echo ""
echo "Pour arrêter : docker-compose down"
