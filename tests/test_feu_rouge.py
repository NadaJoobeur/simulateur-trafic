# tests/test_feu_rouge.py
"""
Tests unitaires pour la classe FeuRouge
"""
import unittest
import sys
import os

# Ajouter le dossier parent au path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from simulateur_trafic.models.feu_rouge import FeuRouge


class TestFeuRouge(unittest.TestCase):
    """Tests unitaires pour la classe FeuRouge"""
    
    def test_cycle_du_feu(self):
        """
        Test de la succession des états du feu au cours d'un cycle complet
        
        Vérifie que le feu passe correctement par les états :
        VERT → ORANGE → ROUGE → VERT
        """
        # Créer un feu avec un cycle de 10 secondes
        feu = FeuRouge(cycle=10)
        
        # État initial : VERT
        self.assertEqual(feu.etat, 'vert', "Le feu devrait commencer à l'état VERT")
        
        # Avancer de 4 secondes (40% du cycle) : toujours VERT
        feu.avancer_temps(4)
        self.assertEqual(feu.etat, 'vert', "Après 4s (40%), le feu devrait être VERT")
        
        # Avancer de 1 seconde (50% du cycle) : toujours VERT (limite)
        feu.avancer_temps(1)
        self.assertEqual(feu.etat, 'vert', "Après 5s (50%), le feu devrait encore être VERT")
        
        # Avancer de 0.5 seconde (55% du cycle) : passage à ORANGE
        feu.avancer_temps(0.5)
        self.assertEqual(feu.etat, 'orange', "Après 5.5s (55%), le feu devrait être ORANGE")
        
        # Avancer de 0.5 seconde (60% du cycle) : passage à ROUGE
        feu.avancer_temps(0.5)
        self.assertEqual(feu.etat, 'rouge', "Après 6s (60%), le feu devrait être ROUGE")
        
        # Avancer de 3 secondes (90% du cycle) : toujours ROUGE
        feu.avancer_temps(3)
        self.assertEqual(feu.etat, 'rouge', "Après 9s (90%), le feu devrait être ROUGE")
        
        # Avancer de 1.5 secondes (105% du cycle) : retour à VERT (nouveau cycle)
        feu.avancer_temps(1.5)
        self.assertEqual(feu.etat, 'vert', "Après 10.5s (nouveau cycle), le feu devrait être VERT")
        
        print("✅ Test du cycle du feu : VERT → ORANGE → ROUGE → VERT réussi")


if __name__ == '__main__':
    unittest.main(verbosity=2)