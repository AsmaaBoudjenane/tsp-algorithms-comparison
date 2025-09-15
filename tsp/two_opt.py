"""
2-opt Local Search TSP Solver
"""

import random
from typing import List, Tuple
from .base_solver import TSPSolver

class TwoOptTSP(TSPSolver):
    """2-opt local search algorithm"""

    def two_opt_swap(self, route: List[int], i: int, k: int) -> List[int]:
        """
        Perform 2-opt swap
        
        Args:
            route (List[int]): Current route
            i (int): Start index of the segment to reverse
            k (int): End index of the segment to reverse
            
        Returns:
            List[int]: New route with 2-opt swap applied
        """
        new_route = route[:i] + route[i:k+1][::-1] + route[k+1:]
        return new_route

    def solve(self, initial_route: List[int] = None, max_iterations: int = None) -> Tuple[List[int], float]:
        """
        Solve TSP using 2-opt local search
        
        Args:
            initial_route (List[int]): Starting route (random if None)
            max_iterations (int): Maximum iterations (None for no limit)
            
        Returns:
            Tuple[List[int], float]: Best route and its distance
        """
        print("Solving TSP using 2-opt Local Search...")

        # Start with initial route (random if not provided)
        if initial_route is None:
            best_route = list(range(self.n_cities))
            random.shuffle(best_route)
        else:
            if not self.validate_route(initial_route):
                raise ValueError("Invalid initial route provided")
            best_route = initial_route.copy()

        best_distance = self.calculate_route_distance(best_route)
        improved = True
        iteration = 0

        print(f"Initial distance: {best_distance:.2f}")

        while improved and (max_iterations is None or iteration < max_iterations):
            improved = False
            for i in range(1, len(best_route) - 2):
                for k in range(i + 1, len(best_route)):
                    if k - i == 1:
                        continue  # Skip adjacent edges

                    new_route = self.two_opt_swap(best_route, i, k)
                    new_distance = self.calculate_route_distance(new_route)

                    if new_distance < best_distance:
                        best_route = new_route
                        best_distance = new_distance
                        improved = True
                        break

                if improved:
                    break

            iteration += 1
            if iteration % 10 == 0:
                print(f"2-opt iteration {iteration}: Distance = {best_distance:.2f}")

        print(f"2-opt converged after {iteration} iterations")
        print(f"Final distance: {best_distance:.2f}")
        return best_route, best_distance

    def solve_with_restarts(self, num_restarts: int = 10) -> Tuple[List[int], float]:
        """
        Solve using 2-opt with multiple random restarts
        
        Args:
            num_restarts (int): Number of random restarts
            
        Returns:
            Tuple[List[int], float]: Best route and its distance across all restarts
        """
        print(f"Solving TSP using 2-opt with {num_restarts} random restarts...")
        
        best_route = None
        best_distance = float('inf')
        
        for restart in range(num_restarts):
            print(f"\nRestart {restart + 1}/{num_restarts}")
            route, distance = self.solve()
            
            if distance < best_distance:
                best_distance = distance
                best_route = route
                print(f"New best distance: {best_distance:.2f}")
        
        print(f"\nBest distance across all restarts: {best_distance:.2f}")
        return best_route, best_distance

    def solve_from_nearest_neighbor(self) -> Tuple[List[int], float]:
        """
        Solve using 2-opt starting from nearest neighbor solution
        
        Returns:
            Tuple[List[int], float]: Best route and its distance
        """
        from .nearest_neighbor import NearestNeighborTSP
        
        print("Solving TSP using 2-opt starting from Nearest Neighbor solution...")
        
        # Get nearest neighbor solution as starting point
        nn_solver = NearestNeighborTSP(self.cities)
        nn_route, nn_distance = nn_solver.solve()
        
        print(f"Starting from Nearest Neighbor distance: {nn_distance:.2f}")
        
        # Improve with 2-opt
        return self.solve(initial_route=nn_route)
    
    def get_algorithm_name(self) -> str:
        """Get algorithm name"""
        return "2-opt Local Search" 
