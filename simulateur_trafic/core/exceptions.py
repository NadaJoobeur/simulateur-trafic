# core/exceptions.py

class SimulationError(Exception):
    """Exception de base pour toutes les erreurs du simulateur."""
    def __init__(self, message="Erreur générale dans la simulation"):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return f"[SimulationError] {self.message}"


class RouteNotFoundError(SimulationError):
    """Route non trouvée dans le réseau."""
    def __init__(self, route_name):
        message = f"La route '{route_name}' est introuvable dans le réseau."
        super().__init__(message)
        self.route_name = route_name


class VehiculeError(SimulationError):
    """Erreur liée aux véhicules."""
    def __init__(self, vehicule_id, message="Erreur liée à un véhicule"):
        full_message = f"Véhicule '{vehicule_id}' : {message}"
        super().__init__(full_message)
        self.vehicule_id = vehicule_id


class ConfigurationError(SimulationError):
    """Erreur lors du chargement du fichier de configuration."""
    def __init__(self, fichier, message="Erreur de configuration"):
        full_message = f"Fichier '{fichier}' : {message}"
        super().__init__(full_message)
        self.fichier = fichier
