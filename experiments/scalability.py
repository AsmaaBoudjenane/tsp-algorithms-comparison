"""
Scalability experiments for TSP algorithms
"""

import time
import matplotlib.pyplot as plt
from tsp import (
    generate_random_cities, NearestNeighborTSP, 
    GeneticTSP, SimulatedAnnealingTSP, TwoOptTSP
)

def experiment_city_count():
    """Experiment with different numbers of cities"""
    print("Running Scalability Experiment")
    print("=" * 40)
    
    city_counts = [5, 8, 10, 15, 20, 25, 30]
    algorithms = ['Nearest Neighbor', 'Genetic Algorithm', 'Simulated Annealing', '2-opt Local Search']

    results_by_size = {}

    for n in city_counts:
        print(f"\nTesting with {n} cities...")
        cities = generate_random_cities(n, seed=42)

        size_results = {}
        for alg_name in algorithms:
            print(f"  Running {alg_name}...")
            
            # Create solver based on algorithm name
            if alg_name == 'Nearest Neighbor':
                solver = NearestNeighborTSP(cities)
            elif alg_name == 'Genetic Algorithm':
                solver = GeneticTSP(cities, generations=200, population_size=50)
            elif alg_name == 'Simulated Annealing':
                solver = SimulatedAnnealingTSP(cities, initial_temp=5000)
            else:  # 2-opt
                solver = TwoOptTSP(cities)

            try:
                start_time = time.time()
                route, distance = solver.solve()
                end_time = time.time()

                size_results[alg_name] = {
                    'distance': distance,
                    'time': end_time - start_time,
                    'success': True
                }
                print(f"    Distance: {distance:.2f}, Time: {end_time - start_time:.3f}s")
                
            except Exception as e:
                size_results[alg_name] = {
                    'distance': float('inf'),
                    'time': 0,
                    'success': False,
                    'error': str(e)
                }
                print(f"    FAILED: {str(e)}")

        results_by_size[n] = size_results

    # Plot scalability results
    plot_scalability_results(city_counts, results_by_size, algorithms)
    
    return results_by_size

def plot_scalability_results(city_counts, results_by_size, algorithms):
    """Plot scalability analysis results"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    for alg_name in algorithms:
        distances = []
        times = []
        valid_counts = []
        
        for n in city_counts:
            result = results_by_size[n].get(alg_name, {})
            if result.get('success', False):
                distances.append(result['distance'])
                times.append(result['time'])
                valid_counts.append(n)

        if valid_counts:  # Only plot if we have valid data
            ax1.plot(valid_counts, distances, marker='o', label=alg_name, linewidth=2)
            ax2.plot(valid_counts, times, marker='o', label=alg_name, linewidth=2)

    ax1.set_title('Solution Quality vs Problem Size')
    ax1.set_xlabel('Number of Cities')
    ax1.set_ylabel('Total Distance')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    ax2.set_title('Execution Time vs Problem Size')
    ax2.set_xlabel('Number of Cities')
    ax2.set_ylabel('Time (seconds)')
    ax2.set_yscale('log')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

def algorithm_parameter_study():
    """Study the effect of algorithm parameters"""
    print("\nAlgorithm Parameter Study")
    print("=" * 30)
    
    # Fixed test case
    cities = generate_random_cities(20, seed=42)
    
    # Genetic Algorithm parameter study
    print("Genetic Algorithm - Population Size Effect:")
    ga_populations = [20, 50, 100, 200, 300]
    ga_results = []
    
    for pop_size in ga_populations:
        print(f"  Testing population size {pop_size}...")
        solver = GeneticTSP(cities, population_size=pop_size, generations=200)
        start_time = time.time()
        route, distance = solver.solve()
        end_time = time.time()
        
        ga_results.append({
            'pop_size': pop_size,
            'distance': distance,
            'time': end_time - start_time
        })
    
    # Simulated Annealing parameter study
    print("\nSimulated Annealing - Initial Temperature Effect:")
    sa_temps = [1000, 5000, 10000, 20000, 50000]
    sa_results = []
    
    for temp in sa_temps:
        print(f"  Testing initial temperature {temp}...")
        solver = SimulatedAnnealingTSP(cities, initial_temp=temp)
        start_time = time.time()
        route, distance = solver.solve(verbose=False)
        end_time = time.time()
        
        sa_results.append({
            'temp': temp,
            'distance': distance,
            'time': end_time - start_time
        })
    
    # Plot parameter study results
    plot_parameter_study(ga_results, sa_results)

def plot_parameter_study(ga_results, sa_results):
    """Plot parameter study results"""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
    
    # GA Population Size vs Distance
    pop_sizes = [r['pop_size'] for r in ga_results]
    ga_distances = [r['distance'] for r in ga_results]
    ga_times = [r['time'] for r in ga_results]
    
    ax1.plot(pop_sizes, ga_distances, 'bo-', linewidth=2)
    ax1.set_title('GA: Population Size vs Solution Quality')
    ax1.set_xlabel('Population Size')
    ax1.set_ylabel('Distance')
    ax1.grid(True, alpha=0.3)
    
    # GA Population Size vs Time
    ax2.plot(pop_sizes, ga_times, 'ro-', linewidth=2)
    ax2.set_title('GA: Population Size vs Execution Time')
    ax2.set_xlabel('Population Size')
    ax2.set_ylabel('Time (seconds)')
    ax2.grid(True, alpha=0.3)
    
    # SA Temperature vs Distance
    temps = [r['temp'] for r in sa_results]
    sa_distances = [r['distance'] for r in sa_results]
    sa_times = [r['time'] for r in sa_results]
    
    ax3.semilogx(temps, sa_distances, 'go-', linewidth=2)
    ax3.set_title('SA: Initial Temperature vs Solution Quality')
    ax3.set_xlabel('Initial Temperature')
    ax3.set_ylabel('Distance')
    ax3.grid(True, alpha=0.3)
    
    # SA Temperature vs Time
    ax4.loglog(temps, sa_times, 'mo-', linewidth=2)
    ax4.set_title('SA: Initial Temperature vs Execution Time')
    ax4.set_xlabel('Initial Temperature')
    ax4.set_ylabel('Time (seconds)')
    ax4.grid(True, alpha=0.3)
    
     
