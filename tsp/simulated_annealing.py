"""
Simulated Annealing TSP Solver
"""

import random
import math
import matplotlib.pyplot as plt
from typing import List, Tuple
from .base_solver import TSPSolver

class SimulatedAnnealingTSP(TSPSolver):
    """Simulated Annealing algorithm for TSP"""

    def __init__(self, cities, initial_temp: float = 10000,
                 cooling_rate: float = 0.995, min_temp: float = 1):
        """
        Initialize Simulated Annealing TSP solver
        
        Args:
            cities: List of City objects
            initial_temp (float): Initial temperature
            cooling_rate (float): Cooling rate (should be < 1.0)
            min_temp (float): Minimum temperature to stop
        """
        super().__init__(cities)
        self.initial_temp = initial_temp
        self.cooling_rate = cooling_rate
        self.min_temp = min_temp
        self.temperature_history = []
        self.distance_history = []

    def get_neighbor(self, route: List[int]) -> List[int]:
        """
        Generate neighbor by swapping two random cities
        
        Args:
            route (List[int]): Current route
            
        Returns:
            List[int]: Neighbor route
        """
        new_route = route.copy()
        i, j = random.sample(range(len(route)), 2)
        new_route[i], new_route[j] = new_route[j], new_route[i]
        return new_route

    def get_neighbor_2opt(self, route: List[int]) -> List[int]:
        """
        Generate neighbor using 2-opt swap
        
        Args:
            route (List[int]): Current route
            
        Returns:
            List[int]: Neighbor route using 2-opt
        """
        new_route = route.copy()
        i = random.randint(0, len(route) - 1)
        j = random.randint(0, len(route) - 1)
        if i > j:
            i, j = j, i
        new_route[i:j+1] = reversed(new_route[i:j+1])
        return new_route

    def accept_probability(self, old_distance: float, new_distance: float, temperature: float) -> float:
        """
        Calculate acceptance probability for a solution
        
        Args:
            old_distance (float): Current solution distance
            new_distance (float): New solution distance
            temperature (float): Current temperature
            
        Returns:
            float: Acceptance probability
        """
        if new_distance < old_distance:
            return 1.0
        if temperature == 0:
            return 0.0
        return math.exp((old_distance - new_distance) / temperature)

    def solve(self, use_2opt: bool = False, verbose: bool = True) -> Tuple[List[int], float]:
        """
        Solve TSP using Simulated Annealing
        
        Args:
            use_2opt (bool): Whether to use 2-opt moves instead of simple swaps
            verbose (bool): Whether to print progress
            
        Returns:
            Tuple[List[int], float]: Best route and its distance
        """
        if verbose:
            neighbor_type = "2-opt" if use_2opt else "swap"
            print(f"Solving TSP using Simulated Annealing ({neighbor_type} moves)...")

        # Initial solution (random)
        current_route = list(range(self.n_cities))
        random.shuffle(current_route)
        current_distance = self.calculate_route_distance(current_route)

        best_route = current_route.copy()
        best_distance = current_distance

        temperature = self.initial_temp
        iteration = 0
        accepted_moves = 0
        rejected_moves = 0

        while temperature > self.min_temp:
            # Get neighbor
            if use_2opt:
                new_route = self.get_neighbor_2opt(current_route)
            else:
                new_route = self.get_neighbor(current_route)
            new_distance = self.calculate_route_distance(new_route)

            # Accept or reject
            if self.accept_probability(current_distance, new_distance, temperature) > random.random():
                current_route = new_route
                current_distance = new_distance
                accepted_moves += 1

                # Update best solution
                if current_distance < best_distance:
                    best_route = current_route.copy()
                    best_distance = current_distance
            else:
                rejected_moves += 1

            # Cool down
            temperature *= self.cooling_rate

            # Track progress
            if iteration % 1000 == 0:
                self.temperature_history.append(temperature)
                self.distance_history.append(best_distance)
                if verbose:
                    acceptance_rate = accepted_moves / (accepted_moves + rejected_moves) * 100
                    print(f"Iteration {iteration}: Temp = {temperature:.2f}, "
                          f"Best = {best_distance:.2f}, Accept rate = {acceptance_rate:.1f}%")

            iteration += 1

        if verbose:
            final_acceptance_rate = accepted_moves / (accepted_moves + rejected_moves) * 100
            print(f"Final: {iteration} iterations, {accepted_moves} accepted moves "
                  f"({final_acceptance_rate:.1f}% acceptance rate)")
            print(f"Final best distance: {best_distance:.2f}")

        return best_route, best_distance

    def plot_annealing_process(self):
        """Plot the annealing process"""
        if not self.temperature_history or not self.distance_history:
            print("No annealing history to plot. Run solve() first.")
            return
            
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))

        # Temperature evolution
        ax1.plot(self.temperature_history)
        ax1.set_title('Temperature Evolution')
        ax1.set_xlabel('Iteration (x1000)')
        ax1.set_ylabel('Temperature')
        ax1.grid(True, alpha=0.3)

        # Distance evolution
        ax2.plot(self.distance_history)
        ax2.set_title('Best Distance Evolution')
        ax2.set_xlabel('Iteration (x1000)')
        ax2.set_ylabel('Distance')
        ax2.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.show()
    
    def get_algorithm_name(self) -> str:
        """Get algorithm name"""
        return "Simulated Annealing"