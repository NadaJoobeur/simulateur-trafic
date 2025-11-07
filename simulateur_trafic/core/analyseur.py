# core/analyseur.py

class Analyseur:
    def __init__(self, reseau):
        self.reseau = reseau
    
    def calculer_statistique_route(self, nom_route):
        """Calculer des statistiques pour une route donnée
        
        Args:
            nom_route: string - le nom de la route
            
        Returns:
            dict avec les statistiques de la route
        """
        # Récupérer la route par son nom (string)
        try:
            route = self.reseau.get_route(nom_route)
            if not route:
                raise ValueError(f"Route '{nom_route}' introuvable.")

            nb_vehicules = len(route.vehicules)
            if nb_vehicules == 0:
                raise ZeroDivisionError("Aucun véhicule sur la route.")

            vitesse_moyenne = sum(v.vitesse for v in route.vehicules) / nb_vehicules
            return {
                'route': nom_route,
                'nb_vehicules': nb_vehicules,
                'vitesse_moyenne': vitesse_moyenne
            }

        except ValueError as e:
            print(f"[Erreur Analyseur] {e}")
            return {'route': nom_route, 'nb_vehicules': 0, 'vitesse_moyenne': 0}
        except ZeroDivisionError:
            print(f"[Erreur Analyseur] Division par zéro sur la route {nom_route}.")
            return {'route': nom_route, 'nb_vehicules': 0, 'vitesse_moyenne': 0}