# prepare_package.ps1
Write-Host "🔧 Préparation du package simulateur-trafic..." -ForegroundColor Cyan

# 1. Nettoyer les anciens builds
Write-Host "`n📦 Nettoyage des anciens builds..." -ForegroundColor Yellow
if (Test-Path "build") { Remove-Item -Recurse -Force build }
if (Test-Path "dist") { Remove-Item -Recurse -Force dist }
if (Test-Path "*.egg-info") { Remove-Item -Recurse -Force *.egg-info }

# 2. Installer les outils nécessaires
Write-Host "`n🔨 Installation des outils de build..." -ForegroundColor Yellow
python -m pip install --upgrade pip
python -m pip install --upgrade setuptools wheel twine build

# 3. Créer les fichiers __init__.py manquants
Write-Host "`n📝 Création des fichiers __init__.py..." -ForegroundColor Yellow
New-Item -ItemType File -Path "simulateur_trafic\__init__.py" -Force | Out-Null
New-Item -ItemType File -Path "simulateur_trafic\models\__init__.py" -Force | Out-Null
New-Item -ItemType File -Path "simulateur_trafic\core\__init__.py" -Force | Out-Null
New-Item -ItemType File -Path "tests\__init__.py" -Force | Out-Null

# 4. Vérifier la structure
Write-Host "`n🔍 Vérification de la structure..." -ForegroundColor Yellow
python -m setup check

# 5. Exécuter les tests
Write-Host "`n🧪 Exécution des tests..." -ForegroundColor Yellow
python -m pytest tests/ -v

Write-Host "`n✅ Préparation terminée!" -ForegroundColor Green