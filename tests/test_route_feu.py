# tests/test_route_feu.py
"""
Tests d'intégration pour Route avec FeuRouge
"""
import unittest
import sys
import os

# Ajouter le dossier parent au path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule
from simulateur_trafic.models.feu_rouge import FeuRouge


class TestRouteFeu(unittest.TestCase):
    """Tests d'intégration entre Route et FeuRouge"""
    
    def test_arret_au_feu_rouge(self):
        """
        Test qu'un véhicule s'arrête correctement devant un feu rouge
        
        Scénario :
        1. Créer une route avec un feu rouge à 200m
        2. Créer un véhicule à 150m (50m avant le feu)
        3. Le feu est rouge
        4. Vérifier que le véhicule ralentit puis s'arrête avant le feu
        """
        # Créer une route de 500m
        route = Route("Avenue_Test", longueur=500, limite_vitesse=50)
        
        # Créer un feu avec un cycle de 30 secondes, commençant au ROUGE
        feu = FeuRouge(cycle=30, etat_initial='rouge')
        
        # Ajouter le feu à la position 200m
        route.ajouter_feu_rouge(feu, position=200)
        
        # Créer un véhicule à 150m (50m avant le feu) avec vitesse de 30 m/s
        vehicule = Vehicule("V1", position=150, vitesse=30, route=route)
        route.ajouter_vehicule(vehicule)
        
        # Vérifier l'état initial
        self.assertEqual(feu.etat, 'rouge', "Le feu devrait être rouge")
        self.assertEqual(vehicule.position, 150, "Position initiale du véhicule : 150m")
        self.assertEqual(vehicule.vitesse, 30, "Vitesse initiale du véhicule : 30 m/s")
        
        # Simuler plusieurs pas de temps jusqu'à l'arrêt
        for i in range(20):
            position_avant = vehicule.position
            vitesse_avant = vehicule.vitesse
            
            # Mettre à jour la route (feu + véhicule)
            route.update(dt=1.0)
            
            # Le véhicule devrait se rapprocher du feu mais ralentir
            if vehicule.position < 195:  # Avant la zone d'arrêt (200 - 5)
                self.assertGreaterEqual(
                    vehicule.position, 
                    position_avant,
                    f"Pas {i}: Le véhicule devrait avancer"
                )
            
            # Une fois proche du feu rouge, la vitesse devrait diminuer
            distance_au_feu = route.position_feu - vehicule.position
            if 0 < distance_au_feu <= 50:
                self.assertLessEqual(
                    vehicule.vitesse,
                    vitesse_avant,
                    f"Pas {i}: Le véhicule devrait ralentir en approchant du feu rouge"
                )
            
            # Si très proche du feu rouge (< 5m), le véhicule doit être arrêté
            if distance_au_feu <= 5:
                self.assertEqual(
                    vehicule.vitesse, 
                    0,
                    f"Pas {i}: Le véhicule devrait être complètement arrêté à {distance_au_feu:.1f}m du feu"
                )
        
        # Vérifications finales
        distance_finale = route.position_feu - vehicule.position
        
        # Le véhicule doit être arrêté
        self.assertEqual(vehicule.vitesse, 0, "Le véhicule devrait être arrêté (vitesse = 0)")
        
        # Le véhicule doit être avant le feu (position < position_feu)
        self.assertLess(
            vehicule.position, 
            route.position_feu,
            "Le véhicule devrait être AVANT le feu rouge"
        )
        
        # Le véhicule doit être dans la zone d'arrêt (< 5m du feu)
        self.assertLessEqual(
            distance_finale,
            5,
            f"Le véhicule devrait être à moins de 5m du feu (distance: {distance_finale:.1f}m)"
        )
        
        print(f"✅ Test arrêt au feu rouge réussi : véhicule arrêté à {distance_finale:.2f}m du feu")


if __name__ == '__main__':
    unittest.main(verbosity=2)