# models/route.py
class Route:
    def __init__(self, nom, longueur, limite_vitesse):
        """
        Initialise une route
        
        Args:
            nom: Nom de la route
            longueur: Longueur de la route en mètres
            limite_vitesse: Vitesse maximale autorisée
        """
        self.nom = nom
        self.longueur = longueur
        self.limite_vitesse = limite_vitesse
        self.vehicules = []
        self.feu_rouge = None  # Référence au feu de circulation
        self.position_feu = None  # Position du feu sur la route

    def ajouter_vehicule(self, vehicule):
        """
        Ajoute un véhicule sur la route
        
        Args:
            vehicule: Véhicule à ajouter
        """
        try:
            if vehicule in self.vehicules:
                raise ValueError(f"Le véhicule {vehicule.identifiant} est déjà sur la route {self.nom}.")
            vehicule.route = self
            self.vehicules.append(vehicule)
        except ValueError as e:
            print(f"[Erreur Route] {e}")
    
    def ajouter_feu_rouge(self, feu, position=None):
        """
        Ajoute un feu de circulation à la route
        
        Args:
            feu: Instance de FeuRouge à ajouter
            position: Position du feu sur la route en mètres.
                     Si None, le feu est placé au milieu de la route
        
        Raises:
            ValueError: Si la position est invalide (hors de la route)
        """
        if position is None:
            position = self.longueur / 2
        if position < 0 or position > self.longueur:
            raise ValueError(
                f"Position du feu invalide: {position}. "
                f"Doit être entre 0 et {self.longueur}"
            )
        
        self.feu_rouge = feu
        self.position_feu = position
        print(f"[Route {self.nom}] Feu de circulation ajouté à la position {position}m")
    
    def update(self, dt=1.0):
        """
        Met à jour l'état de la route : feu de circulation et véhicules
        
        Args:
            dt: Intervalle de temps (delta_t)
        """
        if self.feu_rouge is not None:
            self.feu_rouge.avancer_temps(dt)
        
        for vehicule in self.vehicules:
            if self.feu_rouge is not None and self.position_feu is not None:
                self._gerer_vehicule_au_feu(vehicule, dt)
            else:
                vehicule.avancer(dt)
    
    def _gerer_vehicule_au_feu(self, vehicule, dt):
        """
        Gère le comportement d'un véhicule par rapport au feu de circulation

        Args:
            vehicule: Véhicule à gérer
            dt: Intervalle de temps
        """
        if not self.feu_rouge:
            return

        # Calculer la distance du véhicule au feu    
        distance_au_feu = self.position_feu - vehicule.position

        # Distance de détection et d'arrêt
        zone_detection = 50
        zone_arret = 5

        # Si dans la zone de détection
        if 0 < distance_au_feu <= zone_detection:
            # Ralentir si feu orange ou rouge
            if self.feu_rouge.est_rouge() or self.feu_rouge.est_orange():
                if distance_au_feu <= zone_arret:
                    vehicule.vitesse = 0  # Arrêt complet
                else:
                    vehicule.vitesse = min(vehicule.vitesse, distance_au_feu / dt)
            else:
                vehicule.avancer(dt)
        else:
            vehicule.avancer(dt)
    
    def mettre_a_jour_vehicules(self, delta_t):
        """
        Fait avancer tous les véhicules (ancienne méthode conservée pour compatibilité)
        
        Args:
            delta_t: Intervalle de temps
        """
        self.update(delta_t)
    
    def retirer_feu_rouge(self):
        """Retire le feu de circulation de la route"""
        if self.feu_rouge is not None:
            print(f"[Route {self.nom}] Feu de circulation retiré")
            self.feu_rouge = None
            self.position_feu = None
    
    def a_feu_rouge(self):
        """
        Vérifie si la route possède un feu de circulation
        
        Returns:
            bool: True si un feu est présent, False sinon
        """
        return self.feu_rouge is not None
    
    def __repr__(self):
        feu_info = f", feu à {self.position_feu}m" if self.feu_rouge else ""
        return (f"Route({self.nom}, {self.longueur}m, "
                f"{len(self.vehicules)} véhicules{feu_info})")
