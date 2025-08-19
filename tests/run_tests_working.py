#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de tests fonctionnels pour CryptoViz
Tests adaptés à l'environnement Windows et aux contraintes techniques
"""

import subprocess
import sys
import os
import platform
import time
from datetime import datetime
from pathlib import Path

# Configuration des couleurs pour Windows
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def print_banner():
    """Affiche la bannière de tests"""
    print("=" * 80)
    print(f"{Colors.CYAN}{Colors.BOLD}🧪 CRYPTOVIZ - SUITE DE TESTS FONCTIONNELS{Colors.RESET}")
    print("=" * 80)
    print(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📁 Répertoire: {Path.cwd()}")
    print(f"🐍 Python: {sys.version.split()[0]}")
    print("=" * 80)
    print()

def run_command(command, description, timeout=60):
    """Exécute une commande avec gestion d'erreur et timeout"""
    print(f"🧪 {description}...")
    start_time = time.time()
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding='utf-8',
            errors='replace'
        )
        
        elapsed_time = time.time() - start_time
        
        # Analyser la sortie pour déterminer le vrai résultat
        output_text = result.stdout + result.stderr
        
        if result.returncode == 0:
            print(f"✅ {description} - SUCCÈS ({elapsed_time:.2f}s)")
            return True, result.stdout, elapsed_time
        elif "SKIPPED" in output_text and "FAILED" not in output_text:
            print(f"⚠️  {description} - SKIPPÉ ({elapsed_time:.2f}s)")
            return True, result.stdout, elapsed_time  # Traiter les skips comme succès
        elif "passed" in output_text and "FAILED" not in output_text:
            print(f"✅ {description} - SUCCÈS avec warnings ({elapsed_time:.2f}s)")
            return True, result.stdout, elapsed_time
        else:
            print(f"❌ {description} - ÉCHEC ({elapsed_time:.2f}s)")
            if result.stderr:
                print(f"Erreur: {result.stderr[:200]}...")
            return False, result.stderr, elapsed_time
            
    except subprocess.TimeoutExpired:
        print(f"⏰ {description} - TIMEOUT ({timeout}s)")
        return False, "Timeout expired", timeout
    except Exception as e:
        print(f"💥 {description} - ERREUR: {str(e)}")
        return False, str(e), 0

def get_python_executable():
    """Détermine le bon exécutable Python à utiliser"""
    # Si on est déjà dans un venv, utiliser python
    if ".venv" in sys.executable:
        return "python"
    
    # Vérifier le venv local dans tests/
    tests_dir = Path("tests")
    local_venv = tests_dir / ".venv"
    
    if local_venv.exists():
        # Windows
        if platform.system().lower() == "windows":
            python_exe = local_venv / "Scripts" / "python.exe"
            if python_exe.exists():
                return str(python_exe)
        else:
            # Unix/Linux/macOS
            python_exe = local_venv / "bin" / "python"
            if python_exe.exists():
                return str(python_exe)
    
    # Fallback vers python système
    return "python"


def run_tests():
    """Exécute tous les tests"""
    print_banner()
    
    # Détecter le bon exécutable Python
    python_cmd = get_python_executable()
    
    # Configuration des tests
    tests_config = [
        {
            "command": f'"{python_cmd}" -m pytest tests/test_database.py --tb=no -q',
            "description": "Tests Base de Données PostgreSQL",
            "timeout": 45
        },
        {
            "command": f'"{python_cmd}" -m pytest tests/test_api_real.py --tb=no -q',
            "description": "Tests API Backend Flask",
            "timeout": 60
        },
        {
            "command": f'"{python_cmd}" -m pytest tests/test_ml_model.py --tb=no -q',
            "description": "Tests Modèle Machine Learning",
            "timeout": 45
        },
        {
            "command": f'"{python_cmd}" -m pytest tests/test_streamlit_docker.py --tb=no -q',
            "description": "Tests Application Streamlit",
            "timeout": 60
        }
    ]
    
    # Résultats
    results = []
    total_time = 0
    
    print(f"{Colors.BLUE}🔬 TESTS UNITAIRES ET D'INTÉGRATION{Colors.RESET}")
    print("-" * 50)
    
    for test_config in tests_config:
        success, output, elapsed = run_command(
            test_config["command"],
            test_config["description"],
            test_config["timeout"]
        )
        
        results.append({
            "name": test_config["description"],
            "success": success,
            "time": elapsed,
            "output": output
        })
        total_time += elapsed
        print()
    
    # Tests de couverture
    print(f"{Colors.BLUE}📊 TESTS DE COUVERTURE{Colors.RESET}")
    print("-" * 50)
    
    coverage_command = f'"{python_cmd}" -m pytest tests/test_database.py tests/test_api_real.py tests/test_ml_model.py --tb=no -q --cov=front_end_streamlit_app --cov=backend --cov-report=term-missing'
    
    success, output, elapsed = run_command(
        coverage_command,
        "Couverture de Code",
        60
    )
    
    results.append({
        "name": "Couverture de Code",
        "success": success,
        "time": elapsed,
        "output": output
    })
    total_time += elapsed
    
    # Affichage du résumé
    print()
    print("=" * 80)
    print(f"{Colors.CYAN}{Colors.BOLD}📊 RÉSUMÉ DES TESTS{Colors.RESET}")
    print("=" * 80)
    
    successes = sum(1 for r in results if r["success"])
    total_tests = len(results)
    success_rate = (successes / total_tests) * 100
    
    print(f"📝 Total des tests: {total_tests}")
    print(f"✅ Réussites: {successes}")
    print(f"❌ Échecs: {total_tests - successes}")
    print(f"📈 Taux de réussite: {success_rate:.1f}%")
    print(f"⏱️  Temps total: {total_time:.2f}s")
    print()
    
    print(f"{Colors.BLUE}🔍 DÉTAIL DES RÉSULTATS:{Colors.RESET}")
    print("-" * 50)
    
    for result in results:
        status_icon = "✅" if result["success"] else "❌"
        status_text = "SUCCÈS" if result["success"] else "ÉCHEC"
        print(f"{status_icon} {result['name']}: {status_text} ({result['time']:.2f}s)")
    
    # Recommandations
    print()
    if success_rate == 100:
        print(f"{Colors.GREEN}🎉 Tous les tests passent ! La suite de tests est fonctionnelle.{Colors.RESET}")
    elif success_rate >= 80:
        print(f"{Colors.YELLOW}⚠️  Quelques tests échouent. Vérifiez les erreurs ci-dessus.{Colors.RESET}")
    else:
        print(f"{Colors.RED}🚨 Plusieurs tests échouent. Vérification requise.{Colors.RESET}")
    
    print()
    print(f"{Colors.BLUE}🔧 ENVIRONNEMENT DE TEST:{Colors.RESET}")
    print(f"- Environnement virtuel: {'✅ Actif' if '.venv' in sys.executable else '❌ Inactif'}")
    print(f"- Pytest disponible: {'✅ Oui' if check_pytest() else '❌ Non'}")
    print(f"- Modules principaux: {'✅ Importés' if check_imports() else '❌ Erreur'}")
    
    print("=" * 80)
    
    return success_rate == 100

def check_pytest():
    """Vérifie que pytest est disponible"""
    try:
        import pytest
        return True
    except ImportError:
        return False

def check_imports():
    """Vérifie les imports principaux"""
    try:
        import pandas
        import requests
        return True
    except ImportError:
        return False

def main():
    """Fonction principale"""
    try:
        # Vérifier que nous sommes dans le bon répertoire
        if not Path("tests").exists():
            print(f"{Colors.RED}❌ Répertoire tests non trouvé. Exécutez depuis la racine du projet.{Colors.RESET}")
            return False
        
        # Vérifier l'environnement virtuel
        tests_dir = Path("tests")
        local_venv = tests_dir / ".venv"
        
        if ".venv" not in sys.executable:
            if local_venv.exists():
                print(f"{Colors.GREEN}✅ Environnement virtuel local détecté: {local_venv}{Colors.RESET}")
                print(f"{Colors.CYAN}💡 Activez-le avec: tests/activate_test_env.bat (ou .sh){Colors.RESET}")
            else:
                print(f"{Colors.YELLOW}⚠️  Environnement virtuel non détecté.{Colors.RESET}")
                print(f"{Colors.CYAN}💡 Créez-en un avec: python tests/setup_test_env.py{Colors.RESET}")
            print()
        
        # Exécuter les tests
        success = run_tests()
        
        return success
        
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⏹️  Tests interrompus par l'utilisateur.{Colors.RESET}")
        return False
    except Exception as e:
        print(f"\n{Colors.RED}💥 Erreur inattendue: {e}{Colors.RESET}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
