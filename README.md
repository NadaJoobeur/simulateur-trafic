# 🚗 Simulateur de Trafic Routier

Un simulateur de trafic routier complet développé en Python, permettant de modéliser et analyser le comportement des véhicules sur un réseau routier.

## 📋 Fonctionnalités

- **Gestion des véhicules** : Création, déplacement, changement de route
- **Gestion des routes** : Routes avec capacité limitée, vitesse maximale
- **Réseau routier** : Gestion d'un réseau complet de routes
- **Simulation** : Simulation du trafic sur plusieurs tours
- **Analyse statistiques** : Calcul de vitesse moyenne, détection d'embouteillages
- **Gestion des exceptions** : Gestion robuste des erreurs
- **Configuration JSON** : Chargement de configuration depuis fichiers JSON

## 🚀 Installation

### Via pip (depuis PyPI)

```bash
pip install simulateur-trafic-routier
```

### Depuis les sources

```bash
git clone https://github.com/NadaJoobeur/simulateur-trafic
cd simulateur-trafic
pip install -e .
```

## 📖 Utilisation

### Exemple simple

```python
from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule
from simulateur_trafic.models.reseau import ReseauRoutier
from simulateur_trafic.core.simulateur import Simulateur

# Créer une route
route = Route("A1", longueur=5000, limite_vitesse=130)

# Créer un véhicule
vehicule = Vehicule("V001", position=0, vitesse=100, route=route)

# Ajouter le véhicule sur la route
route.ajouter_vehicule(vehicule)

# Créer un réseau
reseau = ReseauRoutier()
reseau.ajouter_route(route)

# Lancer la simulation
simulateur = Simulateur(reseau=reseau)
simulateur.lancer_simulation(n_tours=10, delta_t=1)
```

### Charger depuis un fichier de configuration

```python
from simulateur_trafic.core.simulateur import Simulateur

# Créer un simulateur avec configuration
simulateur = Simulateur(fichier_config='config_reseau.json')

# Lancer la simulation
simulateur.lancer_simulation(n_tours=100, delta_t=1)

# Sauvegarder les résultats
simulateur.sauvegarder_resultats('resultats.json')
```

### Format du fichier de configuration

```json
{
  "routes": [
    {
      "nom": "A1",
      "longueur": 5000,
      "limite_vitesse": 130,
      "capacite_max": 50
    }
  ],
  "vehicules": [
    {
      "id": "V001",
      "route": "A1",
      "position": 0,
      "vitesse": 120
    }
  ]
}
```

## 🧪 Tests

```bash
# Installer les dépendances de développement
pip install -e ".[dev]"

# Exécuter les tests
pytest

# Avec couverture
pytest --cov=simulateur_trafic --cov-report=html
```

## 📊 Exemple d'analyse

```python
from simulateur_trafic.core.analyseur import Analyseur

# Créer un analyseur
analyseur = Analyseur(reseau)

# Statistiques d'une route
stats = analyseur.calculer_statistique_route("A1")
print(stats)
# {'route': 'A1', 'nb_vehicules': 5, 'vitesse_moyenne': 115.0, ...}

# Statistiques globales
stats_globales = analyseur.calculer_statistiques_globales()
print(stats_globales)

# Détecter les embouteillages
embouteillages = analyseur.detecter_embouteillages(seuil_occupation=80)
print(embouteillages)
```

## 🏗️ Architecture

```
simulateur_trafic/
├── models/           # Modèles de données
│   ├── vehicule.py   # Classe Vehicule
│   ├── route.py      # Classe Route
│   └── reseau.py     # Classe ReseauRoutier
├── core/             # Logique métier
│   ├── simulateur.py # Moteur de simulation
│   ├── analyseur.py  # Analyses statistiques
│   └── exceptions.py # Exceptions personnalisées
└── data/             # Fichiers de configuration
```

## 🛠️ Gestion des erreurs

Le simulateur gère plusieurs types d'exceptions :

- `VitesseInvalideException` : Vitesse négative ou invalide
- `PositionInvalideException` : Position invalide sur une route
- `RoutePleineException` : Route à capacité maximale
- `RouteInexistanteException` : Route non trouvée
- `FichierConfigurationManquantException` : Fichier config introuvable
- `ConfigurationInvalideException` : Configuration JSON invalide

Exemple :

```python
from simulateur_trafic.core.exceptions import VitesseInvalideException

try:
    vehicule = Vehicule("V1", vitesse=-10)  # ❌ Vitesse négative
except VitesseInvalideException as e:
    print(f"Erreur : {e}")
```

## 📦 Dépendances

- Python >= 3.8
- Aucune dépendance externe requise pour l'utilisation de base

### Dépendances de développement

- pytest >= 7.0
- pytest-cov >= 4.0
- coverage >= 7.0

## 📝 License

MIT License - voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 👥 Auteurs

- **NadaJoobeur** - *Développeur principal* - [GitHub](https://github.com/NadaJoobeur)

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📮 Support

Pour toute question ou problème :
- Ouvrir une [issue](https://github.com/NadaJoobeur/simulateur-trafic/issues)
- Envoyer un email à nadajbr725@gmail.com


## 📈 Changelog

### Version 1.0.0 (2025-01-XX)
- ✨ Version initiale
- ✅ Gestion des véhicules et routes
- ✅ Simulation de trafic
- ✅ Analyses statistiques
- ✅ Gestion des exceptions
- ✅ Support de configuration JSON