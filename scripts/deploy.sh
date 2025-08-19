#!/bin/bash

# 🚀 Script de déploiement CryptoViz
# ==================================

set -e  # Arrêter en cas d'erreur

# Configuration
PROJECT_NAME="cryptoviz"
BACKUP_DIR="./backups"
LOG_FILE="deploy_$(date +%Y%m%d_%H%M%S).log"

# Couleurs pour les logs
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Fonction de log
log() {
    echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1" | tee -a "$LOG_FILE"
}

error() {
    echo -e "${RED}[ERREUR]${NC} $1" | tee -a "$LOG_FILE"
    exit 1
}

warning() {
    echo -e "${YELLOW}[ATTENTION]${NC} $1" | tee -a "$LOG_FILE"
}

success() {
    echo -e "${GREEN}[SUCCÈS]${NC} $1" | tee -a "$LOG_FILE"
}

# Vérifications préalables
check_prerequisites() {
    log "🔍 Vérification des prérequis..."
    
    # Docker
    if ! command -v docker &> /dev/null; then
        error "Docker n'est pas installé"
    fi
    
    # Docker Compose
    if ! command -v docker-compose &> /dev/null; then
        error "Docker Compose n'est pas installé"
    fi
    
    # Espace disque
    AVAILABLE_SPACE=$(df / | awk 'NR==2 {print $4}')
    if [ "$AVAILABLE_SPACE" -lt 2000000 ]; then  # 2GB en KB
        warning "Espace disque faible: $(($AVAILABLE_SPACE/1024))MB disponibles"
    fi
    
    success "Prérequis validés"
}

# Backup de la base de données
backup_database() {
    log "💾 Sauvegarde de la base de données..."
    
    mkdir -p "$BACKUP_DIR"
    
    if docker ps | grep -q "cryptoviz_db"; then
        BACKUP_FILE="$BACKUP_DIR/db_backup_$(date +%Y%m%d_%H%M%S).sql"
        
        docker exec cryptoviz_db pg_dump -U cryptoviz_user CryptoViz > "$BACKUP_FILE" || {
            warning "Échec de la sauvegarde DB, continuation..."
            return 0
        }
        
        # Compression
        gzip "$BACKUP_FILE"
        success "Sauvegarde créée: ${BACKUP_FILE}.gz"
        
        # Nettoyage des anciennes sauvegardes (garde les 5 dernières)
        ls -t "$BACKUP_DIR"/db_backup_*.sql.gz 2>/dev/null | tail -n +6 | xargs rm -f
    else
        warning "Base de données non trouvée, pas de sauvegarde"
    fi
}

# Mise à jour des images
update_images() {
    log "📦 Mise à jour des images Docker..."
    
    # Pull des nouvelles images
    docker-compose pull || error "Échec du pull des images"
    
    success "Images mises à jour"
}

# Déploiement progressif
deploy_services() {
    log "🚀 Déploiement des services..."
    
    # Arrêt en douceur des anciens containers
    log "Arrêt des anciens containers..."
    docker-compose down --timeout 30
    
    # Démarrage des nouveaux services
    log "Démarrage des nouveaux services..."
    docker-compose up -d
    
    success "Services déployés"
}

# Tests de santé
health_check() {
    log "🏥 Vérification de santé des services..."
    
    local max_attempts=30
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        log "Tentative $attempt/$max_attempts..."
        
        # Vérifier Streamlit
        if curl -f -s http://localhost:8501 > /dev/null; then
            success "✅ Streamlit OK"
            break
        fi
        
        sleep 10
        ((attempt++))
    done
    
    if [ $attempt -gt $max_attempts ]; then
        error "❌ Services non accessibles après ${max_attempts} tentatives"
    fi
    
    # Tests API
    if curl -f -s http://localhost:5001/health > /dev/null; then
        success "✅ API Bitcoin OK"
    else
        warning "⚠️ API Bitcoin non accessible"
    fi
    
    # Tests Dagster
    if curl -f -s http://localhost:3000 > /dev/null; then
        success "✅ Dagster OK"
    else
        warning "⚠️ Dagster non accessible"
    fi
}

# Nettoyage
cleanup() {
    log "🧹 Nettoyage..."
    
    # Supprimer les images non utilisées
    docker image prune -f
    
    # Supprimer les volumes orphelins
    docker volume prune -f
    
    success "Nettoyage terminé"
}

# Rollback en cas d'échec
rollback() {
    error "🔄 Rollback nécessaire - restauration de la version précédente..."
    
    # Restaurer la dernière sauvegarde
    LATEST_BACKUP=$(ls -t "$BACKUP_DIR"/db_backup_*.sql.gz 2>/dev/null | head -1)
    if [ -n "$LATEST_BACKUP" ]; then
        log "Restauration de $LATEST_BACKUP..."
        gunzip -c "$LATEST_BACKUP" | docker exec -i cryptoviz_db psql -U cryptoviz_user CryptoViz
    fi
    
    # Redémarrer les anciens containers
    docker-compose down
    docker-compose up -d
    
    error "Rollback effectué"
}

# Fonction principale
main() {
    log "🚀 Début du déploiement CryptoViz"
    
    # Trap pour le rollback en cas d'erreur
    trap rollback ERR
    
    check_prerequisites
    backup_database
    update_images
    deploy_services
    health_check
    cleanup
    
    success "🎉 Déploiement terminé avec succès!"
    log "📋 Log sauvegardé dans: $LOG_FILE"
}

# Point d'entrée
if [ "${BASH_SOURCE[0]}" == "${0}" ]; then
    main "$@"
fi
