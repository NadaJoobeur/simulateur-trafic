# core/simulateur.py
from models.reseau import ReseauRoutier
from core.analyseur import Analyseur
import json

class Simulateur:
    def __init__(self, reseau=None):
        if reseau:
            self.reseau=reseau
        else:
            self.reseau= ReseauRoutier()
        self.analyseur= Analyseur(self.reseau)
        self.resultats = []
    def charger_config(self, fichier_config):
        try:
            with open(fichier_config, 'r') as f:
                data = json.load(f)
            return data
        except FileNotFoundError:
            print(f"[Erreur Config] Le fichier {fichier_config} est introuvable.")
            return None
        
    def lancer_simulation(self, n_tours, delta_t):
        """
        Boucle principale de simulation
        n_tours : nombre d’itérations
        delta_t : durée d’un pas de simulation (ex: 1 minute)
        """

        try:
            if n_tours <= 0 or delta_t <= 0:
                raise ValueError("n_tours et delta_t doivent être positifs.")

            for tour in range(n_tours):
                self.reseau.mettre_a_jour(delta_t)
                stats_tour = []
                for nom_route in self.reseau.routes.keys():
                    stat = self.analyseur.calculer_statistique_route(nom_route)
                    stats_tour.append(stat)
                self.resultats.append(stats_tour)
                print(f"Tour {tour+1}/{n_tours} - {stats_tour}")

        except ValueError as e:
            print(f"[Erreur Simulation] {e}")