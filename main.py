import cProfile
import pstats
import traceback

from models.route import Route
from models.vehicule import Vehicule
from models.reseau import ReseauRoutier
from core.simulateur import Simulateur
from core.exceptions import (
    SimulationError,
    RouteNotFoundError,
    VehiculeError,
    ConfigurationError
)


def construire_reseau():
    """Créer un petit réseau de test avec deux routes et deux véhicules"""
    try:
        reseau = ReseauRoutier()

        # Routes
        route1 = Route("Route A", 1000, 50)
        route2 = Route("Route B", 2000, 70)
        reseau.ajouter_route(route1)
        reseau.ajouter_route(route2)

        # Véhicules
        v1 = Vehicule("V1", vitesse=20)
        v2 = Vehicule("V2", vitesse=30)
        route1.ajouter_vehicule(v1)
        route2.ajouter_vehicule(v2)

        return reseau

    except Exception as e:
        raise ConfigurationError(f"Erreur lors de la construction du réseau : {e}")


def executer_simulation():
    """Exécuter la simulation classique"""
    try:
        reseau = construire_reseau()
        simu = Simulateur(reseau)
        simu.lancer_simulation(n_tours=5, delta_t=1)

    except RouteNotFoundError as e:
        print(f"🚧 Erreur : {e}")
    except VehiculeError as e:
        print(f"🚗 Erreur de véhicule : {e}")
    except SimulationError as e:
        print(f"⚠️ Erreur dans la simulation : {e}")
    except Exception:
        print("🚨 Erreur inattendue !")
        traceback.print_exc()


def profiler_simulation():
    """Profiler les performances avec cProfile"""
    try:
        print("\n=== Profilage des performances avec cProfile ===\n")

        profiler = cProfile.Profile()
        profiler.enable()

        reseau = construire_reseau()
        simu = Simulateur(reseau)
        simu.lancer_simulation(n_tours=100, delta_t=1)

        profiler.disable()

        # Résumé des 10 fonctions les plus coûteuses
        stats = pstats.Stats(profiler).sort_stats('cumulative')
        stats.print_stats(10)

    except SimulationError as e:
        print(f"⚠️ Erreur pendant le profilage : {e}")
    except Exception:
        print("🚨 Erreur inattendue pendant le profilage !")
        traceback.print_exc()


if __name__ == "__main__":
    print("🚦 Démarrage du simulateur...\n")

    # 1️⃣ Lancer la simulation normale
    executer_simulation()

    # 2️⃣ Lancer la version profilée
    profiler_simulation()

    print("\n✅ Simulation terminée avec succès.")
