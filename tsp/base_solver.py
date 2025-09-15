
import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple
from .city import City

class TSPSolver:
    """Base class for TSP solving algorithms"""
    
    def __init__(self, cities: List[City]):
        """
        Initialize TSP solver with cities
        
        Args:
            cities (List[City]): List of city objects
        """
        self.cities = cities
        self.n_cities = len(cities)
        self.distance_matrix = self._create_distance_matrix()

    def _create_distance_matrix(self) -> np.ndarray:
        """
        Create distance matrix for faster lookups
        
        Returns:
            np.ndarray: Distance matrix where matrix[i][j] is distance from city i to city j
        """
        matrix = np.zeros((self.n_cities, self.n_cities))
        for i in range(self.n_cities):
            for j in range(self.n_cities):
                matrix[i][j] = self.cities[i].distance_to(self.cities[j])
        return matrix

    def calculate_route_distance(self, route: List[int]) -> float:
        """
        Calculate total distance for a given route
        
        Args:
            route (List[int]): List of city indices representing the route
            
        Returns:
            float: Total distance of the route (including return to start)
        """
        total_distance = 0
        for i in range(len(route)):
            from_city = route[i]
            to_city = route[(i + 1) % len(route)]
            total_distance += self.distance_matrix[from_city][to_city]
        return total_distance

    def plot_route(self, route: List[int], title: str = "TSP Route", figsize: Tuple[int, int] = (10, 8)):
        """
        Visualize the route
        
        Args:
            route (List[int]): Route as list of city indices
            title (str): Plot title
            figsize (Tuple[int, int]): Figure size
        """
        plt.figure(figsize=figsize)

        # Plot cities
        x_coords = [self.cities[i].x for i in range(self.n_cities)]
        y_coords = [self.cities[i].y for i in range(self.n_cities)]
        plt.scatter(x_coords, y_coords, c='red', s=100, zorder=5)

        # Plot route
        route_x = [self.cities[i].x for i in route] + [self.cities[route[0]].x]
        route_y = [self.cities[i].y for i in route] + [self.cities[route[0]].y]
        plt.plot(route_x, route_y, 'b-', linewidth=2, alpha=0.7)

        # Add city labels
        for i, city in enumerate(self.cities):
            plt.annotate(f'{i}', (city.x, city.y), xytext=(5, 5),
                        textcoords='offset points', fontsize=12, fontweight='bold')

        plt.title(f"{title}\nDistance: {self.calculate_route_distance(route):.2f}")
        plt.xlabel("X Coordinate")
        plt.ylabel("Y Coordinate")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

    def solve(self) -> Tuple[List[int], float]:
        """
        Solve the TSP instance - to be implemented by subclasses
        
        Returns:
            Tuple[List[int], float]: Best route and its total distance
            
        Raises:
            NotImplementedError: Must be implemented by subclasses
        """
        raise NotImplementedError("Subclasses must implement the solve method")
    
    def get_algorithm_name(self) -> str:
        """
        Get the name of the algorithm - to be implemented by subclasses
        
        Returns:
            str: Algorithm name
        """
        return self.__class__.__name__.replace('TSP', '').replace('_', ' ')
    
    def validate_route(self, route: List[int]) -> bool:
        """
        Validate that a route visits all cities exactly once
        
        Args:
            route (List[int]): Route to validate
            
        Returns:
            bool: True if route is valid, False otherwise
        """
        if len(route) != self.n_cities:
            return False
        
        if set(route) != set(range(self.n_cities)):
            return False
            
        return True
