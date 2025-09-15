"""
Nearest Neighbor TSP Solver - Fast greedy heuristic
"""

from typing import List, Tuple
from .base_solver import TSPSolver

class NearestNeighborTSP(TSPSolver):
    """Nearest Neighbor heuristic - greedy algorithm"""

    def solve(self, start_city: int = 0) -> Tuple[List[int], float]:
        """
        Solve TSP using Nearest Neighbor heuristic
        
        Args:
            start_city (int): Index of the starting city
            
        Returns:
            Tuple[List[int], float]: Route and its total distance
        """
        print(f"Solving TSP using Nearest Neighbor (starting from city {start_city})...")

        if start_city >= self.n_cities or start_city < 0:
            raise ValueError(f"Invalid start city: {start_city}. Must be between 0 and {self.n_cities-1}")

        unvisited = set(range(self.n_cities))
        route = [start_city]
        unvisited.remove(start_city)
        current_city = start_city

        while unvisited:
            # Find the nearest unvisited city
            nearest_city = min(unvisited,
                             key=lambda city: self.distance_matrix[current_city][city])
            route.append(nearest_city)
            unvisited.remove(nearest_city)
            current_city = nearest_city

        total_distance = self.calculate_route_distance(route)
        print(f"Nearest Neighbor distance: {total_distance:.2f}")
        
        return route, total_distance
    
    def solve_all_starts(self) -> Tuple[List[int], float]:
        """
        Solve using nearest neighbor starting from each city and return the best
        
        Returns:
            Tuple[List[int], float]: Best route and its total distance
        """
        print("Solving TSP using Nearest Neighbor from all starting points...")
        
        best_route = None
        best_distance = float('inf')
        best_start = 0
        
        for start_city in range(self.n_cities):
            route, distance = self.solve(start_city)
            if distance < best_distance:
                best_distance = distance
                best_route = route
                best_start = start_city
        
        print(f"Best start city: {best_start}, Best distance: {best_distance:.2f}")
        return best_route, best_distance
    
    def get_algorithm_name(self) -> str:
        """Get algorithm name"""
        return "Nearest Neighbor" 
