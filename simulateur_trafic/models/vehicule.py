class Vehicule:
    def __init__(self, identifiant, position=0, vitesse=0, route=None):
        self.identifiant= identifiant
        self.position=position
        self.vitesse=vitesse
        self.route= route
    def avancer(self, delta_t):
        """Avancer en fonction de la vitesse et du temps écoulé"""
        try:
            if self.vitesse < 0:
                raise ValueError(f"Vitesse négative pour le véhicule {self.identifiant}")
            if not self.route:
                raise ValueError("Aucune route assignée au véhicule")
            self.position += self.vitesse * delta_t
            if self.position > self.route.longueur:
                self.position = self.route.longueur  # Arrêt au bout de la route
        except ValueError as e:
            print(f"[Erreur Véhicule] {e}")

    def changer_de_route(self, nouvelle_route):
        """Changer de route"""
        self.route = nouvelle_route
        self.position = 0
