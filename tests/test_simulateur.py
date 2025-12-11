# tests/test_simulateur.py
import pytest
from simulateur_trafic.core.simulateur import Simulateur
from simulateur_trafic.models.reseau import ReseauRoutier
from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule


class TestSimulateur:
    """Tests d'intégration pour la classe Simulateur"""
    
    def test_creation_simulateur_sans_reseau(self):
        """Test de la création d'un simulateur sans réseau"""
        sim = Simulateur()
        assert sim.reseau is not None
        assert isinstance(sim.reseau, ReseauRoutier)
        assert sim.analyseur is not None
        assert sim.resultats == []
    
    def test_creation_simulateur_avec_reseau(self, reseau_simple):
        """Test de la création d'un simulateur avec un réseau existant"""
        sim = Simulateur(reseau=reseau_simple)
        assert sim.reseau == reseau_simple
        assert sim.analyseur is not None
        assert sim.resultats == []
    
    def test_simulation_un_tour(self, reseau_simple):
        """Test d'exécution d'une simulation sur un tour"""
        sim = Simulateur(reseau=reseau_simple)
        vehicule = reseau_simple.routes["A1"].vehicules[0]
        position_initiale = vehicule.position
        
        # Lancer une simulation d'un tour
        sim.lancer_simulation(n_tours=1, delta_t=5)
        
        # Vérifier que le véhicule a avancé
        assert vehicule.position == position_initiale + (vehicule.vitesse * 5)
        
        # Vérifier que des résultats ont été enregistrés
        assert len(sim.resultats) == 1
    
    def test_simulation_plusieurs_tours(self, reseau_simple):
        """Test d'exécution d'une simulation sur plusieurs tours sans erreur"""
        sim = Simulateur(reseau=reseau_simple)
        vehicule = reseau_simple.routes["A1"].vehicules[0]
        
        n_tours = 10
        delta_t = 2
        
        # Lancer la simulation
        sim.lancer_simulation(n_tours=n_tours, delta_t=delta_t)
        
        # Vérifier le nombre de résultats
        assert len(sim.resultats) == n_tours
        
        # Vérifier la position finale du véhicule
        deplacement_total = vehicule.vitesse * delta_t * n_tours
        position_attendue = min(deplacement_total, vehicule.route.longueur)
        assert vehicule.position == position_attendue
    
    def test_simulation_reseau_multiple_routes(self, reseau_complet):
        """Test de simulation avec un réseau complexe"""
        sim = Simulateur(reseau=reseau_complet)
        
        # Récupérer les véhicules
        v1 = reseau_complet.routes["R1"].vehicules[0]
        v2 = reseau_complet.routes["R1"].vehicules[1]
        v3 = reseau_complet.routes["R2"].vehicules[0]
        
        positions_initiales = {
            'v1': v1.position,
            'v2': v2.position,
            'v3': v3.position
        }
        
        n_tours = 5
        delta_t = 10
        
        # Lancer la simulation
        sim.lancer_simulation(n_tours=n_tours, delta_t=delta_t)
        
        # Vérifier que tous les véhicules ont avancé
        assert v1.position > positions_initiales['v1']
        assert v2.position > positions_initiales['v2']
        assert v3.position > positions_initiales['v3']
        
        # Vérifier le nombre de résultats
        assert len(sim.resultats) == n_tours
        
        # Vérifier que chaque tour a des statistiques pour chaque route
        for stats_tour in sim.resultats:
            assert len(stats_tour) == 2  # 2 routes dans reseau_complet
    
    def test_simulation_reseau_vide(self):
        """Test de simulation avec un réseau vide"""
        sim = Simulateur()
        
        # Ne devrait pas générer d'erreur
        sim.lancer_simulation(n_tours=5, delta_t=1)
        
        assert len(sim.resultats) == 5
    
    def test_simulation_zero_tours(self, reseau_simple):
        """Test de simulation avec zéro tours"""
        sim = Simulateur(reseau=reseau_simple)
        
        sim.lancer_simulation(n_tours=0, delta_t=5)
        
        assert len(sim.resultats) == 0
    
    def test_simulation_delta_t_different(self, reseau_simple):
        """Test de simulation avec différents delta_t"""
        sim = Simulateur(reseau=reseau_simple)
        vehicule = reseau_simple.routes["A1"].vehicules[0]
        
        # Test avec delta_t = 1
        sim.lancer_simulation(n_tours=1, delta_t=1)
        position_apres_dt1 = vehicule.position
        assert position_apres_dt1 == vehicule.vitesse * 1
        
        # Réinitialiser
        vehicule.position = 0
        sim2 = Simulateur(reseau=reseau_simple)
        
        # Test avec delta_t = 10
        sim2.lancer_simulation(n_tours=1, delta_t=10)
        position_apres_dt10 = vehicule.position
        assert position_apres_dt10 == vehicule.vitesse * 10
    
    def test_resultats_simulation_structure(self, reseau_complet):
        """Test de la structure des résultats de simulation"""
        sim = Simulateur(reseau=reseau_complet)
        
        sim.lancer_simulation(n_tours=3, delta_t=5)
        
        # Vérifier la structure des résultats
        assert len(sim.resultats) == 3
        
        for stats_tour in sim.resultats:
            assert isinstance(stats_tour, list)
            assert len(stats_tour) > 0  # Au moins une route a des stats
    
    def test_simulation_longue_duree(self, reseau_simple):
        """Test d'une simulation de longue durée"""
        sim = Simulateur(reseau=reseau_simple)
        vehicule = reseau_simple.routes["A1"].vehicules[0]
        
        # Simulation longue qui devrait faire atteindre la fin de la route
        sim.lancer_simulation(n_tours=50, delta_t=5)
        
        # Le véhicule devrait être à la fin de la route
        assert vehicule.position == vehicule.route.longueur
        assert len(sim.resultats) == 50
    
    def test_simulation_preservation_coherence(self, reseau_complet):
        """Test que la simulation préserve la cohérence du réseau"""
        sim = Simulateur(reseau=reseau_complet)
        
        # Vérifier l'état initial
        nb_routes_init = len(reseau_complet.routes)
        nb_vehicules_r1 = len(reseau_complet.routes["R1"].vehicules)
        nb_vehicules_r2 = len(reseau_complet.routes["R2"].vehicules)
        
        # Lancer la simulation
        sim.lancer_simulation(n_tours=10, delta_t=5)
        
        # Vérifier que la structure du réseau n'a pas changé
        assert len(reseau_complet.routes) == nb_routes_init
        assert len(reseau_complet.routes["R1"].vehicules) == nb_vehicules_r1
        assert len(reseau_complet.routes["R2"].vehicules) == nb_vehicules_r2
    
    def test_simulation_incrementation_progressive(self, reseau_simple):
        """Test que les véhicules avancent progressivement à chaque tour"""
        sim = Simulateur(reseau=reseau_simple)
        vehicule = reseau_simple.routes["A1"].vehicules[0]
        
        positions = [vehicule.position]
        
        # Lancer plusieurs tours et enregistrer les positions
        for _ in range(5):
            sim.lancer_simulation(n_tours=1, delta_t=3)
            positions.append(vehicule.position)
        
        # Vérifier que les positions augmentent (ou restent à la fin de la route)
        for i in range(len(positions) - 1):
            assert positions[i+1] >= positions[i]