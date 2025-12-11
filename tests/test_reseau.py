# tests/test_reseau.py
import pytest
from simulateur_trafic.models.reseau import ReseauRoutier
from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule


class TestReseauRoutier:
    """Tests unitaires pour la classe ReseauRoutier"""
    
    def test_creation_reseau(self):
        """Test de la création d'un réseau vide"""
        reseau = ReseauRoutier()
        assert reseau.routes == {}
        assert reseau.intersections == []
    
    def test_ajout_route_simple(self):
        """Test de l'ajout d'une route au réseau"""
        reseau = ReseauRoutier()
        route = Route("A1", 1000, 30)
        
        reseau.ajouter_route(route)
        
        assert "A1" in reseau.routes
        assert reseau.routes["A1"] == route
        assert len(reseau.routes) == 1
    
    def test_ajout_plusieurs_routes(self):
        """Test de l'ajout de plusieurs routes"""
        reseau = ReseauRoutier()
        route1 = Route("A1", 1000, 30)
        route2 = Route("A2", 2000, 50)
        route3 = Route("N7", 1500, 40)
        
        reseau.ajouter_route(route1)
        reseau.ajouter_route(route2)
        reseau.ajouter_route(route3)
        
        assert len(reseau.routes) == 3
        assert "A1" in reseau.routes
        assert "A2" in reseau.routes
        assert "N7" in reseau.routes
    
    def test_get_route_existante(self, reseau_simple, route_simple):
        """Test de la récupération d'une route existante"""
        route_recuperee = reseau_simple.get_route(route_simple.nom)  # ← Passer le NOM
        assert route_recuperee == route_simple
        assert route_recuperee.nom == "A1"
    
    def test_get_route_non_existante(self):
        """Test de la récupération d'une route qui n'existe pas"""
        reseau = ReseauRoutier()
        route_fictive = Route("X99", 1000, 30)
        
        route_recuperee = reseau.get_route(route_fictive)
        assert route_recuperee is None
    
    def test_mise_a_jour_reseau_simple(self, reseau_simple):
        """Test de la mise à jour de l'ensemble des routes"""
        # Récupérer le véhicule du réseau simple
        vehicule = reseau_simple.routes["A1"].vehicules[0]
        position_initiale = vehicule.position
        
        # Mettre à jour le réseau
        delta_t = 5
        reseau_simple.mettre_a_jour(delta_t)
        
        # Vérifier que le véhicule a avancé
        position_attendue = position_initiale + (vehicule.vitesse * delta_t)
        assert vehicule.position == position_attendue
    
    def test_mise_a_jour_reseau_multiple_routes(self, reseau_complet):
        """Test de la mise à jour d'un réseau avec plusieurs routes"""
        # Récupérer les positions initiales
        v1 = reseau_complet.routes["R1"].vehicules[0]
        v2 = reseau_complet.routes["R1"].vehicules[1]
        v3 = reseau_complet.routes["R2"].vehicules[0]
        
        pos1_init = v1.position
        pos2_init = v2.position
        pos3_init = v3.position
        
        # Mettre à jour le réseau
        delta_t = 10
        reseau_complet.mettre_a_jour(delta_t)
        
        # Vérifier que tous les véhicules ont avancé
        assert v1.position == pos1_init + (v1.vitesse * delta_t)  # 0 + 200 = 200
        assert v2.position == pos2_init + (v2.vitesse * delta_t)  # 500 + 300 = 800
        assert v3.position == pos3_init + (v3.vitesse * delta_t)  # 0 + 250 = 250
    
    def test_mise_a_jour_reseau_vide(self):
        """Test de la mise à jour d'un réseau vide"""
        reseau = ReseauRoutier()
        # Ne devrait pas générer d'erreur
        reseau.mettre_a_jour(5)
        assert len(reseau.routes) == 0
    
    def test_mise_a_jour_multiple_iterations(self, reseau_simple):
        """Test de plusieurs mises à jour successives"""
        vehicule = reseau_simple.routes["A1"].vehicules[0]
        
        # Première mise à jour
        reseau_simple.mettre_a_jour(2)
        assert vehicule.position == 20
        
        # Deuxième mise à jour
        reseau_simple.mettre_a_jour(3)
        assert vehicule.position == 50
        
        # Troisième mise à jour
        reseau_simple.mettre_a_jour(5)
        assert vehicule.position == 100
    
    def test_coherence_reseau_apres_ajouts(self):
        """Test de la cohérence globale après plusieurs opérations"""
        reseau = ReseauRoutier()
        
        # Créer et ajouter des routes
        route1 = Route("R1", 1000, 30)
        route2 = Route("R2", 2000, 50)
        
        reseau.ajouter_route(route1)
        reseau.ajouter_route(route2)
        
        # Ajouter des véhicules
        v1 = Vehicule("V1", position=0, vitesse=10)
        v2 = Vehicule("V2", position=0, vitesse=20)
        
        route1.ajouter_vehicule(v1)
        route2.ajouter_vehicule(v2)
        
        # Vérifier la cohérence
        assert len(reseau.routes) == 2
        assert len(route1.vehicules) == 1
        assert len(route2.vehicules) == 1
        assert v1.route == route1
        assert v2.route == route2
    
    def test_remplacement_route_meme_nom(self):
        """Test du remplacement d'une route avec le même nom"""
        reseau = ReseauRoutier()
        route1 = Route("A1", 1000, 30)
        route2 = Route("A1", 2000, 50)
        
        reseau.ajouter_route(route1)
        reseau.ajouter_route(route2)
        
        # La deuxième route devrait remplacer la première
        assert len(reseau.routes) == 1
        assert reseau.routes["A1"] == route2
        assert reseau.routes["A1"].longueur == 2000
    
    def test_reseau_avec_routes_sans_vehicules(self):
        """Test d'un réseau avec des routes mais sans véhicules"""
        reseau = ReseauRoutier()
        route1 = Route("R1", 1000, 30)
        route2 = Route("R2", 2000, 50)
        
        reseau.ajouter_route(route1)
        reseau.ajouter_route(route2)
        
        # Mise à jour sans véhicules ne devrait pas causer d'erreur
        reseau.mettre_a_jour(10)
        
        assert len(route1.vehicules) == 0
        assert len(route2.vehicules) == 0