"""
Brute Force TSP Solver - Exact solution for small instances
"""

from itertools import permutations
from typing import List, Tuple
from .base_solver import TSPSolver

class BruteForceTSP(TSPSolver):
    """Brute force algorithm - finds optimal solution but only feasible for small instances"""

    def solve(self) -> Tuple[List[int], float]:
        """
        Solve TSP using brute force approach - tries all possible permutations
        
        Returns:
            Tuple[List[int], float]: Optimal route and its distance
            
        Raises:
            ValueError: If problem size is too large (>10 cities)
        """
        print(f"Solving TSP using Brute Force with {self.n_cities} cities...")

        if self.n_cities > 10:
            raise ValueError("Brute force not recommended for more than 10 cities! "
                           f"Number of permutations: {self._factorial(self.n_cities - 1):,}")

        best_route = None
        best_distance = float('inf')
        permutations_checked = 0

        # Try all possible permutations (fix first city to reduce by factor of n)
        for perm in permutations(range(1, self.n_cities)):
            route = [0] + list(perm)  # Start from city 0
            distance = self.calculate_route_distance(route)
            permutations_checked += 1

            if distance < best_distance:
                best_distance = distance
                best_route = route.copy()

        print(f"Checked {permutations_checked:,} permutations")
        print(f"Optimal distance found: {best_distance:.2f}")
        
        return best_route, best_distance
    
    def _factorial(self, n: int) -> int:
        """Calculate factorial"""
        if n <= 1:
            return 1
        return n * self._factorial(n - 1)
    
    def get_algorithm_name(self) -> str:
        """Get algorithm name"""
        return "Brute Force (Exact)" 
