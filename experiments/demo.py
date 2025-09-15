"""
Main demonstration of all TSP algorithms
"""

from tsp import (
    generate_random_cities, benchmark_algorithms, 
    plot_comparison, plot_all_routes, visualize_cities
)

def main_demo():
    """Main demonstration of all algorithms"""
    print("Traveling Salesman Problem - Algorithm Comparison")
    print("=" * 60)

    # Generate test cities
    n_cities = 15  # Adjust based on your needs
    cities = generate_random_cities(n_cities, seed=42)

    print(f"Generated {n_cities} random cities")

    # Visualize cities
    visualize_cities(cities, "Cities to Visit")

    # Benchmark all algorithms
    include_bf = n_cities <= 10  # Only include brute force for small instances
    results = benchmark_algorithms(cities, include_brute_force=include_bf)

    # Show detailed results
    print("\n" + "=" * 60)
    print("DETAILED RESULTS")
    print("=" * 60)

    for name, result in results.items():
        if result['success']:
            print(f"\n{name}:")
            print(f"  Route: {result['route']}")
            print(f"  Distance: {result['distance']:.2f}")
            print(f"  Time: {result['time']:.3f} seconds")
        else:
            print(f"\n{name}: FAILED - {result.get('error', 'Unknown error')}")

    # Plot comparisons
    plot_comparison(results)
    plot_all_routes(cities, results)

    # Show evolution plots for GA and SA
    if 'Genetic Algorithm' in results and results['Genetic Algorithm']['success']:
        results['Genetic Algorithm']['solver'].plot_evolution()

    if 'Simulated Annealing' in results and results['Simulated Annealing']['success']:
        results['Simulated Annealing']['solver'].plot_annealing_process()

    print("\nDemo completed! You can now experiment with different parameters and city configurations.")

def small_instance_demo():
    """Demonstration with a small instance to include brute force"""
    print("Small Instance Demo (including Brute Force)")
    print("=" * 50)
    
    # Generate small instance
    n_cities = 8
    cities = generate_random_cities(n_cities, seed=123)
    
    print(f"Generated {n_cities} cities for exact comparison")
    
    # Visualize cities
    visualize_cities(cities, "Small Instance Cities")
    
    # Benchmark all algorithms including brute force
    results = benchmark_algorithms(cities, include_brute_force=True)
    
    # Show results with optimality gaps
    print("\n" + "=" * 50)
    print("RESULTS WITH OPTIMALITY ANALYSIS")
    print("=" * 50)
    
    optimal_distance = None
    if 'Brute Force' in results and results['Brute Force']['success']:
        optimal_distance = results['Brute Force']['distance']
        print(f"Optimal distance (Brute Force): {optimal_distance:.2f}")
    
    for name, result in results.items():
        if result['success']:
            gap = ""
            if optimal_distance and name != 'Brute Force':
                gap_percent = ((result['distance'] - optimal_distance) / optimal_distance) * 100
                gap = f" (Gap: +{gap_percent:.1f}%)"
            
            print(f"{name}: {result['distance']:.2f}{gap} - {result['time']:.3f}s")
    
    # Plot results
    plot_comparison(results)
    plot_all_routes(cities, results)

def custom_demo():
    """Custom demonstration with user parameters"""
    print("Custom Demo")
    print("=" * 30)
    
    try:
        n_cities = int(input("Enter number of cities (5-25): "))
        if n_cities < 5 or n_cities > 25:
            print("Using default: 15 cities")
            n_cities = 15
    except ValueError:
        print("Invalid input. Using default: 15 cities")
        n_cities = 15
    
    cities = generate_random_cities(n_cities, seed=42)
    
    print(f"Running demo with {n_cities} cities...")
    
    # Visualize cities
    visualize_cities(cities, f"Custom Demo - {n_cities} Cities")
    
    # Benchmark algorithms
    include_bf = n_cities <= 10
    if include_bf:
        print("Including Brute Force algorithm (small instance)")
    
    results = benchmark_algorithms(cities, include_brute_force=include_bf)
    
    # Show results
    print("\nResults:")
    for name, result in results.items():
        if result['success']:
            print(f"{name}: {result['distance']:.2f} (Time: {result['time']:.3f}s)")
    
    # Plot results
    plot_comparison(results)
    plot_all_routes(cities, results)

if __name__ == "__main__":
    main_demo() 
