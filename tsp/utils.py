"""
Utility functions for TSP algorithms
"""

import random
import time
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import List, Dict, Tuple
from .city import City
from .base_solver import TSPSolver

# Set style for better plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def generate_random_cities(n_cities: int, seed: int = 42, bounds: Tuple[float, float] = (0, 100)) -> List[City]:
    """
    Generate random cities for testing
    
    Args:
        n_cities (int): Number of cities to generate
        seed (int): Random seed for reproducibility
        bounds (Tuple[float, float]): (min, max) bounds for coordinates
        
    Returns:
        List[City]: List of randomly generated cities
    """
    random.seed(seed)
    np.random.seed(seed)

    cities = []
    min_bound, max_bound = bounds
    
    for i in range(n_cities):
        x = random.uniform(min_bound, max_bound)
        y = random.uniform(min_bound, max_bound)
        cities.append(City(x, y, f"City_{i}"))

    return cities

def generate_circle_cities(n_cities: int, radius: float = 50, center: Tuple[float, float] = (50, 50)) -> List[City]:
    """
    Generate cities arranged in a circle (useful for testing)
    
    Args:
        n_cities (int): Number of cities
        radius (float): Circle radius
        center (Tuple[float, float]): Circle center coordinates
        
    Returns:
        List[City]: List of cities arranged in a circle
    """
    cities = []
    cx, cy = center
    
    for i in range(n_cities):
        angle = 2 * np.pi * i / n_cities
        x = cx + radius * np.cos(angle)
        y = cy + radius * np.sin(angle)
        cities.append(City(x, y, f"City_{i}"))
    
    return cities

def benchmark_algorithms(cities: List[City], include_brute_force: bool = True) -> Dict:
    """
    Benchmark all algorithms and compare results
    
    Args:
        cities (List[City]): List of cities to solve
        include_brute_force (bool): Whether to include brute force (only for small instances)
        
    Returns:
        Dict: Results dictionary with algorithm performance
    """
    from .brute_force import BruteForceTSP
    from .nearest_neighbor import NearestNeighborTSP
    from .genetic import GeneticTSP
    from .simulated_annealing import SimulatedAnnealingTSP
    from .two_opt import TwoOptTSP
    
    results = {}

    print(f"Benchmarking algorithms on {len(cities)} cities...")
    print("=" * 50)

    # Initialize solvers
    solvers = {
        'Nearest Neighbor': NearestNeighborTSP(cities),
        'Genetic Algorithm': GeneticTSP(cities, generations=300),
        'Simulated Annealing': SimulatedAnnealingTSP(cities),
        '2-opt Local Search': TwoOptTSP(cities)
    }

    if include_brute_force and len(cities) <= 10:
        solvers['Brute Force'] = BruteForceTSP(cities)

    # Run each algorithm
    for name, solver in solvers.items():
        print(f"\nRunning {name}...")
        start_time = time.time()
        
        try:
            route, distance = solver.solve()
            end_time = time.time()
            
            results[name] = {
                'route': route,
                'distance': distance,
                'time': end_time - start_time,
                'solver': solver,
                'success': True
            }

            print(f"{name}: Distance = {distance:.2f}, Time = {end_time - start_time:.3f}s")
            
        except Exception as e:
            end_time = time.time()
            results[name] = {
                'route': None,
                'distance': float('inf'),
                'time': end_time - start_time,
                'solver': solver,
                'success': False,
                'error': str(e)
            }
            print(f"{name}: FAILED - {str(e)}")

    return results

def plot_comparison(results: Dict):
    """
    Plot comparison of algorithm results
    
    Args:
        results (Dict): Results from benchmark_algorithms
    """
    # Filter successful results
    successful_results = {k: v for k, v in results.items() if v['success']}
    
    if not successful_results:
        print("No successful results to plot")
        return
    
    algorithms = list(successful_results.keys())
    distances = [successful_results[alg]['distance'] for alg in algorithms]
    times = [successful_results[alg]['time'] for alg in algorithms]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # Distance comparison
    bars1 = ax1.bar(algorithms, distances, color=plt.cm.Set3(np.linspace(0, 1, len(algorithms))))
    ax1.set_title('Algorithm Comparison - Solution Quality')
    ax1.set_ylabel('Total Distance')
    ax1.tick_params(axis='x', rotation=45)

    # Add value labels on bars
    for bar, distance in zip(bars1, distances):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{distance:.1f}', ha='center', va='bottom')

    # Time comparison
    bars2 = ax2.bar(algorithms, times, color=plt.cm.Set3(np.linspace(0, 1, len(algorithms))))
    ax2.set_title('Algorithm Comparison - Execution Time')
    ax2.set_ylabel('Time (seconds)')
    ax2.set_yscale('log')  # Log scale for better visualization
    ax2.tick_params(axis='x', rotation=45)

    # Add value labels on bars
    for bar, time_val in zip(bars2, times):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height * 1.1,
                f'{time_val:.3f}s', ha='center', va='bottom')

    plt.tight_layout()
    plt.show()

def plot_all_routes(cities: List[City], results: Dict):
    """
    Plot all algorithm results in subplots
    
    Args:
        cities (List[City]): List of cities
        results (Dict): Results from benchmark_algorithms
    """
    # Filter successful results
    successful_results = {k: v for k, v in results.items() if v['success']}
    
    if not successful_results:
        print("No successful results to plot")
        return
    
    n_algorithms = len(successful_results)
    cols = 3
    rows = (n_algorithms + cols - 1) // cols

    fig, axes = plt.subplots(rows, cols, figsize=(15, 5 * rows))
    if rows == 1 and cols == 1:
        axes = [axes]
    elif rows == 1:
        axes = axes.reshape(1, -1)

    solver = TSPSolver(cities)  # For plotting utility

    for idx, (name, result) in enumerate(successful_results.items()):
        row, col = divmod(idx, cols)
        if rows == 1:
            ax = axes[col] if cols > 1 else axes[0]
        else:
            ax = axes[row, col]

        # Plot cities
        x_coords = [city.x for city in cities]
        y_coords = [city.y for city in cities]
        ax.scatter(x_coords, y_coords, c='red', s=100, zorder=5)

        # Plot route
        route = result['route']
        route_x = [cities[i].x for i in route] + [cities[route[0]].x]
        route_y = [cities[i].y for i in route] + [cities[route[0]].y]
        ax.plot(route_x, route_y, 'b-', linewidth=2, alpha=0.7)

        ax.set_title(f"{name}\nDistance: {result['distance']:.2f}")
        ax.grid(True, alpha=0.3)

    # Hide empty subplots
    for idx in range(n_algorithms, rows * cols):
        row, col = divmod(idx, cols)
        if rows == 1:
            if cols > 1 and col < len(axes):
                axes[col].set_visible(False)
        else:
            axes[row, col].set_visible(False)

    plt.tight_layout()
    plt.show()

def visualize_cities(cities: List[City], title: str = "Cities"):
    """
    Visualize just the cities without any route
    
    Args:
        cities (List[City]): List of cities to visualize
        title (str): Plot title
    """
    plt.figure(figsize=(10, 8))
    x_coords = [city.x for city in cities]
    y_coords = [city.y for city in cities]
    plt.scatter(x_coords, y_coords, c='red', s=100, zorder=5)

    for i, city in enumerate(cities):
        plt.annotate(f'{i}', (city.x, city.y), xytext=(5, 5),
                    textcoords='offset points', fontsize=12, fontweight='bold')

    plt.title(f"{title} ({len(cities)} cities)")
    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def calculate_improvement_percentage(baseline_distance: float, improved_distance: float) -> float:
    """
    Calculate percentage improvement between two distances
    
    Args:
        baseline_distance (float): Baseline distance
        improved_distance (float): Improved distance
        
    Returns:
        float: Percentage improvement (positive means improvement)
    """
    if baseline_distance == 0:
        return 0
    return ((baseline_distance - improved_distance) / baseline_distance) * 100 
