# tests/conftest.py
import pytest
from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule
from simulateur_trafic.models.reseau import ReseauRoutier

@pytest.fixture
def route_simple():
    """Fixture pour créer une route simple"""
    return Route("A1", 1000, 30)

@pytest.fixture
def route_longue():
    """Fixture pour créer une route longue"""
    return Route("A2", 5000, 50)

@pytest.fixture
def vehicule_exemple(route_simple):
    """Fixture pour créer un véhicule exemple"""
    return Vehicule("V1", position=0, vitesse=10, route=route_simple)

@pytest.fixture
def vehicule_rapide(route_simple):
    """Fixture pour créer un véhicule rapide"""
    return Vehicule("V2", position=100, vitesse=25, route=route_simple)

@pytest.fixture
def reseau_simple(route_simple, vehicule_exemple):
    """Fixture pour créer un réseau simple avec une route et un véhicule"""
    reseau = ReseauRoutier()
    reseau.ajouter_route(route_simple)
    route_simple.ajouter_vehicule(vehicule_exemple)
    return reseau

@pytest.fixture
def reseau_complet():
    """Fixture pour créer un réseau avec plusieurs routes et véhicules"""
    reseau = ReseauRoutier()
    
    # Créer plusieurs routes
    route1 = Route("R1", 2000, 40)
    route2 = Route("R2", 3000, 50)
    
    # Ajouter les routes au réseau
    reseau.ajouter_route(route1)
    reseau.ajouter_route(route2)
    
    # Créer et ajouter des véhicules
    v1 = Vehicule("V1", position=0, vitesse=20, route=route1)
    v2 = Vehicule("V2", position=500, vitesse=30, route=route1)
    v3 = Vehicule("V3", position=0, vitesse=25, route=route2)
    
    route1.ajouter_vehicule(v1)
    route1.ajouter_vehicule(v2)
    route2.ajouter_vehicule(v3)
    
    return reseau