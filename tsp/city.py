"""
City class for TSP representation
"""

import math

class City:
    """Represents a city with x, y coordinates"""
    
    def __init__(self, x: float, y: float, name: str = ""):
        """
        Initialize a city with coordinates and optional name
        
        Args:
            x (float): X coordinate
            y (float): Y coordinate  
            name (str): Optional city name
        """
        self.x = x
        self.y = y
        self.name = name

    def distance_to(self, other_city) -> float:
        """
        Calculate Euclidean distance to another city
        
        Args:
            other_city (City): Another city instance
            
        Returns:
            float: Euclidean distance between cities
        """
        return math.sqrt((self.x - other_city.x)**2 + (self.y - other_city.y)**2)

    def __repr__(self):
        """String representation of the city"""
        if self.name:
            return f"City({self.name}: {self.x}, {self.y})"
        return f"City({self.x}, {self.y})"
    
    def __str__(self):
        """Human-readable string representation"""
        return self.__repr__()
    
    def __eq__(self, other):
        """Check equality based on coordinates"""
        if not isinstance(other, City):
            return False
        return self.x == other.x and self.y == other.y
    
    def __hash__(self):
        """Make City hashable for use in sets/dicts"""
        return hash((self.x, self.y)) 
