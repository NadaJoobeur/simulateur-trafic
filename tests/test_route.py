# tests/test_route.py
import pytest
from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule


class TestRoute:
    """Tests unitaires pour la classe Route"""
    
    def test_creation_route(self):
        """Test de la création d'une route"""
        route = Route("A1", 1000, 30)
        assert route.nom == "A1"
        assert route.longueur == 1000
        assert route.limite_vitesse == 30
        assert route.vehicules == []
    
    def test_ajout_vehicule(self, route_simple):
        """Test que l'ajout de véhicule fonctionne"""
        v1 = Vehicule("V1", position=0, vitesse=10)
        
        # Avant ajout
        assert len(route_simple.vehicules) == 0
        assert v1.route is None
        
        # Ajouter le véhicule
        route_simple.ajouter_vehicule(v1)
        
        # Après ajout
        assert len(route_simple.vehicules) == 1
        assert v1 in route_simple.vehicules
        assert v1.route == route_simple
    
    def test_ajout_plusieurs_vehicules(self, route_simple):
        """Test de l'ajout de plusieurs véhicules"""
        v1 = Vehicule("V1", position=0, vitesse=10)
        v2 = Vehicule("V2", position=100, vitesse=20)
        v3 = Vehicule("V3", position=200, vitesse=15)
        
        route_simple.ajouter_vehicule(v1)
        route_simple.ajouter_vehicule(v2)
        route_simple.ajouter_vehicule(v3)
        
        assert len(route_simple.vehicules) == 3
        assert v1 in route_simple.vehicules
        assert v2 in route_simple.vehicules
        assert v3 in route_simple.vehicules
        
        # Vérifier que tous les véhicules ont la bonne route
        assert v1.route == route_simple
        assert v2.route == route_simple
        assert v3.route == route_simple
    
    def test_mise_a_jour_vehicules(self, route_simple):
        """Test que la mise à jour avance les véhicules"""
        v1 = Vehicule("V1", position=0, vitesse=10)
        v2 = Vehicule("V2", position=100, vitesse=20)
        
        route_simple.ajouter_vehicule(v1)
        route_simple.ajouter_vehicule(v2)
        
        # Positions initiales
        pos1_initiale = v1.position
        pos2_initiale = v2.position
        
        # Mettre à jour avec delta_t = 5
        delta_t = 5
        route_simple.mettre_a_jour_vehicules(delta_t)
        
        # Vérifier que les véhicules ont avancé
        assert v1.position == pos1_initiale + (v1.vitesse * delta_t)  # 0 + 50 = 50
        assert v2.position == pos2_initiale + (v2.vitesse * delta_t)  # 100 + 100 = 200
    
    def test_mise_a_jour_vehicules_multiples_iterations(self, route_simple):
        """Test de plusieurs mises à jour successives"""
        v1 = Vehicule("V1", position=0, vitesse=10)
        route_simple.ajouter_vehicule(v1)
        
        # Première mise à jour
        route_simple.mettre_a_jour_vehicules(2)
        assert v1.position == 20
        
        # Deuxième mise à jour
        route_simple.mettre_a_jour_vehicules(3)
        assert v1.position == 50
        
        # Troisième mise à jour
        route_simple.mettre_a_jour_vehicules(5)
        assert v1.position == 100
    
    def test_mise_a_jour_sans_vehicule(self, route_simple):
        """Test que la mise à jour fonctionne même sans véhicule"""
        # Ne devrait pas générer d'erreur
        route_simple.mettre_a_jour_vehicules(5)
        assert len(route_simple.vehicules) == 0
    
    def test_vehicule_atteint_fin_route(self, route_simple):
        """Test qu'un véhicule s'arrête à la fin de la route"""
        v1 = Vehicule("V1", position=950, vitesse=20)
        route_simple.ajouter_vehicule(v1)
        
        # Avancer suffisamment pour dépasser la longueur
        route_simple.mettre_a_jour_vehicules(10)  # 950 + 200 = 1150 > 1000
        
        # Le véhicule doit être à la fin de la route
        assert v1.position == route_simple.longueur
    
    def test_ordre_vehicules_preserve(self, route_simple):
        """Test que l'ordre d'ajout des véhicules est préservé"""
        v1 = Vehicule("V1", position=0, vitesse=10)
        v2 = Vehicule("V2", position=100, vitesse=20)
        v3 = Vehicule("V3", position=200, vitesse=15)
        
        route_simple.ajouter_vehicule(v1)
        route_simple.ajouter_vehicule(v2)
        route_simple.ajouter_vehicule(v3)
        
        assert route_simple.vehicules[0] == v1
        assert route_simple.vehicules[1] == v2
        assert route_simple.vehicules[2] == v3
    
    def test_route_avec_limite_vitesse_elevee(self):
        """Test d'une route avec une limite de vitesse élevée"""
        route_rapide = Route("Autoroute", 10000, 130)
        v1 = Vehicule("V1", position=0, vitesse=100)
        
        route_rapide.ajouter_vehicule(v1)
        route_rapide.mettre_a_jour_vehicules(10)
        
        assert v1.position == 1000
        assert v1.position < route_rapide.longueur