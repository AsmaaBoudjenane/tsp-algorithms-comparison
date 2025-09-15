import pytest
from tsp.utils import generate_random_cities
from tsp.nearest_neighbor import NearestNeighborTSP
from tsp.genetic import GeneticTSP
from tsp.simulated_annealing import SimulatedAnnealingTSP
from tsp.two_opt import TwoOptTSP
from tsp.brute_force import BruteForceTSP

# Helper function to validate routes
def is_valid_route(route, n_cities):
    return sorted(route) == list(range(n_cities))

@pytest.fixture
def small_cities():
    # Small dataset (5 cities) for fast testing
    return generate_random_cities(5, seed=123)

def test_nearest_neighbor(small_cities):
    solver = NearestNeighborTSP(small_cities)
    route, distance = solver.solve()
    assert is_valid_route(route, len(small_cities))
    assert distance > 0

def test_genetic_algorithm(small_cities):
    solver = GeneticTSP(small_cities, generations=10, population_size=20)
    route, distance = solver.solve()
    assert is_valid_route(route, len(small_cities))
    assert distance > 0

def test_simulated_annealing(small_cities):
    solver = SimulatedAnnealingTSP(small_cities, initial_temp=1000, cooling_rate=0.99)
    route, distance = solver.solve()
    assert is_valid_route(route, len(small_cities))
    assert distance > 0

def test_two_opt(small_cities):
    solver = TwoOptTSP(small_cities)
    route, distance = solver.solve()
    assert is_valid_route(route, len(small_cities))
    assert distance > 0

def test_brute_force(small_cities):
    solver = BruteForceTSP(small_cities)
    route, distance = solver.solve()
    assert is_valid_route(route, len(small_cities))
    assert distance > 0
 
