#!/usr/bin/env python3
"""
🧪 CryptoViz - Configuration Environnement de Test
================================================================

Ce script configure un environnement virtuel Python dédié aux tests
dans le répertoire tests/ pour isoler les dépendances.

Usage:
    python tests/setup_test_env.py

Fonctionnalités:
- Création d'un .venv local dans tests/
- Installation automatique des dépendances de test
- Vérification de l'installation
- Scripts d'activation générés
"""

import os
import sys
import subprocess
import platform
from pathlib import Path


class Colors:
    """Codes couleurs pour la sortie console"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def print_banner():
    """Affiche la bannière du script"""
    print(f"{Colors.CYAN}{'='*80}{Colors.RESET}")
    print(f"{Colors.BOLD}🧪 CRYPTOVIZ - CONFIGURATION ENVIRONNEMENT DE TEST{Colors.RESET}")
    print(f"{Colors.CYAN}{'='*80}{Colors.RESET}")
    print(f"📅 Configuration d'un environnement virtuel dédié aux tests")
    print(f"📁 Répertoire: {os.getcwd()}")
    print(f"🐍 Python: {sys.version.split()[0]}")
    print(f"{Colors.CYAN}{'='*80}{Colors.RESET}\n")


def run_command(command, description, capture_output=True):
    """
    Exécute une commande système avec gestion d'erreurs
    
    Args:
        command (str): Commande à exécuter
        description (str): Description de l'action
        capture_output (bool): Capturer la sortie ou l'afficher en direct
    
    Returns:
        bool: True si succès, False sinon
    """
    print(f"🔧 {description}...")
    
    try:
        if capture_output:
            result = subprocess.run(
                command,
                shell=True,
                check=True,
                capture_output=True,
                text=True,
                encoding='utf-8',
                errors='replace'
            )
            return True
        else:
            result = subprocess.run(command, shell=True, check=True)
            return True
            
    except subprocess.CalledProcessError as e:
        print(f"{Colors.RED}❌ Erreur lors de: {description}{Colors.RESET}")
        if capture_output and e.stderr:
            print(f"Détails: {e.stderr}")
        return False
    except Exception as e:
        print(f"{Colors.RED}❌ Erreur inattendue: {e}{Colors.RESET}")
        return False


def check_python_version():
    """Vérifie que la version Python est compatible"""
    print(f"🐍 Vérification de Python...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"{Colors.RED}❌ Python 3.8+ requis, détecté: {version.major}.{version.minor}{Colors.RESET}")
        return False
    
    print(f"{Colors.GREEN}✅ Python {version.major}.{version.minor}.{version.micro} compatible{Colors.RESET}")
    return True


def create_virtual_environment():
    """Crée l'environnement virtuel dans tests/.venv"""
    tests_dir = Path(__file__).parent
    venv_path = tests_dir / ".venv"
    
    print(f"📂 Création de l'environnement virtuel dans: {venv_path}")
    
    # Supprimer l'ancien environnement s'il existe
    if venv_path.exists():
        print(f"🗑️  Suppression de l'ancien environnement...")
        try:
            import shutil
            shutil.rmtree(venv_path)
        except Exception as e:
            print(f"{Colors.YELLOW}⚠️  Impossible de supprimer l'ancien .venv: {e}{Colors.RESET}")
    
    # Créer le nouvel environnement
    command = f'python -m venv "{venv_path}"'
    success = run_command(command, "Création de l'environnement virtuel")
    
    if success:
        print(f"{Colors.GREEN}✅ Environnement virtuel créé: {venv_path}{Colors.RESET}")
        return venv_path
    else:
        print(f"{Colors.RED}❌ Échec de la création de l'environnement virtuel{Colors.RESET}")
        return None


def get_activation_commands(venv_path):
    """Retourne les commandes d'activation selon l'OS"""
    system = platform.system().lower()
    
    if system == "windows":
        activate_script = venv_path / "Scripts" / "activate.bat"
        python_exe = venv_path / "Scripts" / "python.exe"
        pip_exe = venv_path / "Scripts" / "pip.exe"
    else:
        activate_script = venv_path / "bin" / "activate"
        python_exe = venv_path / "bin" / "python"
        pip_exe = venv_path / "bin" / "pip"
    
    return {
        "activate": str(activate_script),
        "python": str(python_exe),
        "pip": str(pip_exe)
    }


def install_dependencies(venv_path):
    """Installe les dépendances de test"""
    commands = get_activation_commands(venv_path)
    python_exe = commands["python"]
    pip_exe = commands["pip"]
    
    # Mise à jour de pip
    success = run_command(
        f'"{python_exe}" -m pip install --upgrade pip',
        "Mise à jour de pip"
    )
    if not success:
        return False
    
    # Installation des dépendances depuis requirements.txt
    requirements_file = Path(__file__).parent / "requirements.txt"
    
    if requirements_file.exists():
        success = run_command(
            f'"{pip_exe}" install -r "{requirements_file}"',
            "Installation des dépendances de test",
            capture_output=False  # Afficher en direct pour voir la progression
        )
        if not success:
            return False
    else:
        print(f"{Colors.YELLOW}⚠️  Fichier requirements.txt non trouvé: {requirements_file}{Colors.RESET}")
        
        # Installation manuelle des dépendances critiques
        critical_packages = [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "pytest-mock>=3.10.0",
            "requests-mock>=1.10.0",
            "requests>=2.28.0"
        ]
        
        for package in critical_packages:
            success = run_command(
                f'"{pip_exe}" install {package}',
                f"Installation de {package}"
            )
            if not success:
                print(f"{Colors.YELLOW}⚠️  Échec installation {package}, continuons...{Colors.RESET}")
    
    return True


def verify_installation(venv_path):
    """Vérifie que l'installation est correcte"""
    commands = get_activation_commands(venv_path)
    python_exe = commands["python"]
    
    print(f"🔍 Vérification de l'installation...")
    
    # Test pytest
    success = run_command(
        f'"{python_exe}" -c "import pytest; print(\'pytest:\', pytest.__version__)"',
        "Vérification pytest"
    )
    if not success:
        print(f"{Colors.RED}❌ Pytest non installé correctement{Colors.RESET}")
        return False
    
    # Test modules optionnels
    optional_modules = [
        ("requests", "requests"),
        ("requests_mock", "requests-mock"),
        ("pytest_cov", "pytest-cov"),
        ("pytest_mock", "pytest-mock")
    ]
    
    for module, package in optional_modules:
        try:
            result = subprocess.run(
                [python_exe, "-c", f"import {module}; print('{package}: OK')"],
                capture_output=True,
                text=True,
                check=True
            )
            print(f"{Colors.GREEN}✅ {package}: OK{Colors.RESET}")
        except:
            print(f"{Colors.YELLOW}⚠️  {package}: Non disponible{Colors.RESET}")
    
    return True


def create_activation_scripts(venv_path):
    """Crée des scripts d'activation pratiques"""
    tests_dir = Path(__file__).parent
    commands = get_activation_commands(venv_path)
    
    # Script Windows
    bat_content = f"""@echo off
echo 🧪 Activation environnement de test CryptoViz
call "{commands['activate']}"
echo ✅ Environnement de test activé
echo 💡 Utilisez: python -m pytest tests/ --tb=no -q
"""
    
    with open(tests_dir / "activate_test_env.bat", "w", encoding="utf-8") as f:
        f.write(bat_content)
    
    # Script Unix/Linux/macOS
    sh_content = f"""#!/bin/bash
echo "🧪 Activation environnement de test CryptoViz"
source "{commands['activate']}"
echo "✅ Environnement de test activé"
echo "💡 Utilisez: python -m pytest tests/ --tb=no -q"
"""
    
    with open(tests_dir / "activate_test_env.sh", "w", encoding="utf-8") as f:
        f.write(sh_content)
    
    # Rendre le script shell exécutable sur Unix
    try:
        os.chmod(tests_dir / "activate_test_env.sh", 0o755)
    except:
        pass  # Ignore les erreurs sur Windows
    
    print(f"{Colors.GREEN}✅ Scripts d'activation créés:{Colors.RESET}")
    print(f"   - Windows: tests/activate_test_env.bat")
    print(f"   - Unix/Linux: tests/activate_test_env.sh")


def print_usage_instructions(venv_path):
    """Affiche les instructions d'utilisation"""
    commands = get_activation_commands(venv_path)
    system = platform.system().lower()
    
    print(f"\n{Colors.BLUE}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}🎉 ENVIRONNEMENT DE TEST CONFIGURÉ AVEC SUCCÈS !{Colors.RESET}")
    print(f"{Colors.BLUE}{'='*60}{Colors.RESET}")
    
    print(f"\n📁 Emplacement: {venv_path}")
    
    print(f"\n🚀 ACTIVATION RAPIDE:")
    if system == "windows":
        print(f"   {Colors.CYAN}tests\\activate_test_env.bat{Colors.RESET}")
    else:
        print(f"   {Colors.CYAN}source tests/activate_test_env.sh{Colors.RESET}")
    
    print(f"\n🔧 ACTIVATION MANUELLE:")
    if system == "windows":
        print(f"   {Colors.CYAN}{commands['activate']}{Colors.RESET}")
    else:
        print(f"   {Colors.CYAN}source {commands['activate']}{Colors.RESET}")
    
    print(f"\n🧪 LANCEMENT DES TESTS:")
    print(f"   {Colors.CYAN}python -m pytest tests/ --tb=no -q{Colors.RESET}")
    print(f"   {Colors.CYAN}python tests/run_tests_working.py{Colors.RESET}")
    
    print(f"\n📊 EXEMPLES DE COMMANDES:")
    print(f"   {Colors.CYAN}python -m pytest tests/test_api_real.py --tb=no -q{Colors.RESET}")
    print(f"   {Colors.CYAN}python -m pytest tests/ --cov=backend --tb=no -q{Colors.RESET}")
    print(f"   {Colors.CYAN}python -m pytest -m \"api\" --tb=no -q{Colors.RESET}")
    
    print(f"\n{Colors.BLUE}{'='*60}{Colors.RESET}")


def main():
    """Fonction principale"""
    print_banner()
    
    # Vérifications préalables
    if not check_python_version():
        sys.exit(1)
    
    # Créer l'environnement virtuel
    venv_path = create_virtual_environment()
    if not venv_path:
        sys.exit(1)
    
    # Installer les dépendances
    if not install_dependencies(venv_path):
        print(f"{Colors.RED}❌ Échec de l'installation des dépendances{Colors.RESET}")
        sys.exit(1)
    
    # Vérifier l'installation
    if not verify_installation(venv_path):
        print(f"{Colors.RED}❌ Échec de la vérification{Colors.RESET}")
        sys.exit(1)
    
    # Créer les scripts d'activation
    create_activation_scripts(venv_path)
    
    # Afficher les instructions
    print_usage_instructions(venv_path)


if __name__ == "__main__":
    main()
