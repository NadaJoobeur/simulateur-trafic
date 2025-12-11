# simulateur_trafic/models/feu_rouge.py
"""
Classe FeuRouge
"""

class FeuRouge:
    """
    Feu de circulation avec cycle : VERT → ORANGE → ROUGE → VERT
    """

    def __init__(self, cycle=10, etat_initial='vert'):
        """
        Initialise le feu de circulation

        Args:
            cycle : durée totale du cycle en secondes
            etat_initial : 'vert', 'orange' ou 'rouge'
        """
        self.cycle = cycle
        self.temps_ecoule = 0.0
        self.etat = etat_initial

        # Durée relative de chaque état selon le test attendu
        self.duree_vert = 0.5 * cycle    # 50% du cycle
        self.duree_orange = 0.05 * cycle # 5% du cycle
        self.duree_rouge = 0.45 * cycle  # 45% du cycle

        # Mettre à jour le temps écoulé selon l'état initial
        if etat_initial == 'vert':
            self.temps_ecoule = 0.0
        elif etat_initial == 'orange':
            self.temps_ecoule = self.duree_vert
        elif etat_initial == 'rouge':
            self.temps_ecoule = self.duree_vert + self.duree_orange
        else:
            raise ValueError(f"Etat initial invalide : {etat_initial}")

        self._mettre_a_jour_etat()

    def avancer_temps(self, dt):
        """
        Avancer le temps du feu de dt secondes
        """
        self.temps_ecoule += dt
        self.temps_ecoule %= self.cycle
        self._mettre_a_jour_etat()

    def _mettre_a_jour_etat(self):
        """
        Met à jour l'état du feu selon le temps écoulé
        """
        if self.temps_ecoule < self.duree_vert:
            self.etat = 'vert'
        elif self.temps_ecoule < self.duree_vert + self.duree_orange:
            self.etat = 'orange'
        else:
            self.etat = 'rouge'

    # Méthodes utiles pour les véhicules
    def est_vert(self):
        return self.etat == 'vert'

    def est_orange(self):
        return self.etat == 'orange'

    def est_rouge(self):
        return self.etat == 'rouge'
