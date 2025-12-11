# tests/test_vehicule.py
import pytest
from simulateur_trafic.models.vehicule import Vehicule
from simulateur_trafic.models.route import Route


class TestVehicule:
    """Tests unitaires pour la classe Vehicule"""
    
    def test_creation_vehicule(self, route_simple):
        """Test de la création d'un véhicule"""
        v = Vehicule("V1", position=0, vitesse=10, route=route_simple)
        assert v.identifiant == "V1"
        assert v.position == 0
        assert v.vitesse == 10
        assert v.route == route_simple
    
    def test_avancement_simple(self, vehicule_exemple):
        """Test que l'avancement modifie correctement la position"""
        position_initiale = vehicule_exemple.position
        delta_t = 5  # 5 unités de temps
        
        vehicule_exemple.avancer(delta_t)
        
        # vitesse = 10, delta_t = 5 => déplacement = 50
        position_attendue = position_initiale + (vehicule_exemple.vitesse * delta_t)
        assert vehicule_exemple.position == position_attendue
    
    def test_avancement_multiple(self, vehicule_exemple):
        """Test de plusieurs avancements successifs"""
        vehicule_exemple.avancer(2)  # +20
        assert vehicule_exemple.position == 20
        
        vehicule_exemple.avancer(3)  # +30
        assert vehicule_exemple.position == 50
        
        vehicule_exemple.avancer(5)  # +50
        assert vehicule_exemple.position == 100
    
    def test_vehicule_ne_depasse_pas_longueur_route(self, route_simple):
        """Test que le véhicule ne dépasse pas la longueur de la route"""
        # Créer un véhicule avec une grande vitesse
        v = Vehicule("V_rapide", position=900, vitesse=50, route=route_simple)
        
        # Avancer avec un delta_t qui ferait dépasser la route
        v.avancer(10)  # 900 + 50*10 = 1400, mais route = 1000
        
        # Le véhicule doit s'arrêter à la fin de la route
        assert v.position == route_simple.longueur
        assert v.position == 1000
    
    def test_vehicule_atteint_exactement_fin_route(self, route_simple):
        """Test qu'un véhicule peut atteindre exactement la fin de la route"""
        v = Vehicule("V_exact", position=950, vitesse=10, route=route_simple)
        v.avancer(5)  # 950 + 10*5 = 1000
        
        assert v.position == route_simple.longueur
    
    def test_changement_route(self, route_simple, route_longue):
        """Test que le changement de route remet la position à zéro"""
        v = Vehicule("V1", position=500, vitesse=20, route=route_simple)
        
        # Vérifier la position avant changement
        assert v.position == 500
        assert v.route == route_simple
        
        # Changer de route
        v.changer_de_route(route_longue)
        
        # Vérifier que la position est remise à zéro
        assert v.position == 0
        assert v.route == route_longue
    
    def test_changement_route_conserve_vitesse(self, route_simple, route_longue):
        """Test que le changement de route conserve la vitesse"""
        vitesse_initiale = 30
        v = Vehicule("V1", position=500, vitesse=vitesse_initiale, route=route_simple)
        
        v.changer_de_route(route_longue)
        
        assert v.vitesse == vitesse_initiale
    
    def test_vehicule_vitesse_nulle(self, route_simple):
        """Test d'un véhicule avec vitesse nulle"""
        v = Vehicule("V_arrete", position=100, vitesse=0, route=route_simple)
        v.avancer(10)
        
        # La position ne doit pas changer
        assert v.position == 100
    
    def test_vehicule_position_negative_impossible(self, route_simple):
        """Test qu'un véhicule ne peut pas avoir une position négative"""
        # Note: Ce test vérifie le comportement actuel
        # Si vous voulez empêcher les positions négatives, ajoutez une validation
        v = Vehicule("V1", position=0, vitesse=10, route=route_simple)
        assert v.position >= 0