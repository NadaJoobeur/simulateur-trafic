class Route:
    def __init__(self,nom,longueur,limite_vitesse):
                 self.nom=nom
                 self.longueur=longueur
                 self.limite_vitesse=limite_vitesse
                 self.vehicules=[]

    def ajouter_vehicule(self, vehicule):
        try:
            if vehicule in self.vehicules:
                raise ValueError(f"Le véhicule {vehicule.identifiant} est déjà sur la route {self.nom}.")
            vehicule.route = self
            self.vehicules.append(vehicule)
        except ValueError as e:
            print(f"[Erreur Route] {e}")
    
    def mettre_a_jour_vehicules(self,delta_t):
        """Faire avancer tous les véhicules"""
        for v in self.vehicules:
               v.avancer(delta_t)

