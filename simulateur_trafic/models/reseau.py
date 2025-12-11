from simulateur_trafic.models.route import Route

class ReseauRoutier:
    def __init__(self):
        self.routes = {}  # dictionnaire {nom_route: objet Route}
        self.intersections = []

    def ajouter_route(self, route):
        self.routes[route.nom] = route

    def get_route(self, nom_route):
        """Récupérer une route par son nom
        
        Args:
            nom_route: string - le nom de la route à récupérer
            
        Returns:
            Route ou None si la route n'existe pas
        """
        return self.routes.get(nom_route)
    
    def mettre_a_jour(self, delta_t):
        """Faire évoluer toutes les routes du réseau"""
        for route in self.routes.values():
            route.mettre_a_jour_vehicules(delta_t)
