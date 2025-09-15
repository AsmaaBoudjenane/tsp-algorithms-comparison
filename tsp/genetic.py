"""
Genetic Algorithm TSP Solver
"""

import random
import pandas as pd
import matplotlib.pyplot as plt
from typing import List, Tuple
from .base_solver import TSPSolver

class GeneticTSP(TSPSolver):
    """Genetic Algorithm for TSP"""

    def __init__(self, cities, population_size: int = 100, elite_size: int = 20,
                 mutation_rate: float = 0.01, generations: int = 500):
        """
        Initialize Genetic Algorithm TSP solver
        
        Args:
            cities: List of City objects
            population_size (int): Size of the population
            elite_size (int): Number of elite individuals to keep
            mutation_rate (float): Probability of mutation
            generations (int): Number of generations to evolve
        """
        super().__init__(cities)
        self.population_size = population_size
        self.elite_size = elite_size
        self.mutation_rate = mutation_rate
        self.generations = generations
        self.fitness_history = []

    def create_route(self) -> List[int]:
        """Create a random route"""
        route = list(range(self.n_cities))
        random.shuffle(route)
        return route

    def initial_population(self) -> List[List[int]]:
        """Create initial population of random routes"""
        return [self.create_route() for _ in range(self.population_size)]

    def route_fitness(self, route: List[int]) -> float:
        """
        Calculate fitness (1/distance) for a route
        
        Args:
            route (List[int]): Route as list of city indices
            
        Returns:
            float: Fitness value (higher is better)
        """
        distance = self.calculate_route_distance(route)
        return 1 / distance if distance > 0 else float('inf')

    def rank_routes(self, population: List[List[int]]) -> List[Tuple[int, float]]:
        """
        Rank routes by fitness
        
        Args:
            population (List[List[int]]): Population of routes
            
        Returns:
            List[Tuple[int, float]]: List of (index, fitness) tuples sorted by fitness
        """
        fitness_results = [(i, self.route_fitness(population[i]))
                          for i in range(len(population))]
        return sorted(fitness_results, key=lambda x: x[1], reverse=True)

    def selection(self, ranked_pop: List[Tuple[int, float]]) -> List[int]:
        """
        Select parents for breeding using elite selection and roulette wheel
        
        Args:
            ranked_pop (List[Tuple[int, float]]): Ranked population
            
        Returns:
            List[int]: Selected parent indices
        """
        selection_results = []
        df = pd.DataFrame(ranked_pop, columns=["Index", "Fitness"])
        df['cum_sum'] = df.Fitness.cumsum()
        df['cum_perc'] = 100 * df.cum_sum / df.Fitness.sum()

        # Elite selection
        for i in range(self.elite_size):
            selection_results.append(ranked_pop[i][0])

        # Roulette wheel selection for remaining
        for i in range(len(ranked_pop) - self.elite_size):
            pick = 100 * random.random()
            for j in range(len(ranked_pop)):
                if pick <= df.iat[j, 3]:
                    selection_results.append(ranked_pop[j][0])
                    break
        return selection_results

    def breed(self, parent1: List[int], parent2: List[int]) -> List[int]:
        """
        Create offspring using order crossover
        
        Args:
            parent1 (List[int]): First parent route
            parent2 (List[int]): Second parent route
            
        Returns:
            List[int]: Child route
        """
        gene_a = int(random.random() * len(parent1))
        gene_b = int(random.random() * len(parent1))

        start_gene = min(gene_a, gene_b)
        end_gene = max(gene_a, gene_b)

        child_p1 = parent1[start_gene:end_gene]
        child_p2 = [item for item in parent2 if item not in child_p1]

        return child_p1 + child_p2

    def breed_population(self, mating_pool: List[List[int]]) -> List[List[int]]:
        """
        Breed entire population
        
        Args:
            mating_pool (List[List[int]]): Selected parents
            
        Returns:
            List[List[int]]: New population
        """
        children = []
        length = len(mating_pool) - self.elite_size
        pool = random.sample(mating_pool, len(mating_pool))

        # Keep elite
        for i in range(self.elite_size):
            children.append(mating_pool[i])

        # Breed remaining
        for i in range(length):
            child = self.breed(pool[i], pool[len(mating_pool) - i - 1])
            children.append(child)

        return children

    def mutate(self, individual: List[int]) -> List[int]:
        """
        Mutate an individual using swap mutation
        
        Args:
            individual (List[int]): Individual to mutate
            
        Returns:
            List[int]: Mutated individual
        """
        for swapped in range(len(individual)):
            if random.random() < self.mutation_rate:
                swap_with = int(random.random() * len(individual))
                city1 = individual[swapped]
                city2 = individual[swap_with]
                individual[swapped] = city2
                individual[swap_with] = city1
        return individual

    def mutate_population(self, population: List[List[int]]) -> List[List[int]]:
        """
        Mutate entire population
        
        Args:
            population (List[List[int]]): Population to mutate
            
        Returns:
            List[List[int]]: Mutated population
        """
        mutated_pop = []
        for ind in range(len(population)):
            mutated_ind = self.mutate(population[ind])
            mutated_pop.append(mutated_ind)
        return mutated_pop

    def solve(self) -> Tuple[List[int], float]:
        """
        Solve TSP using Genetic Algorithm
        
        Returns:
            Tuple[List[int], float]: Best route and its distance
        """
        print(f"Solving TSP using Genetic Algorithm ({self.generations} generations)...")

        # Create initial population
        population = self.initial_population()

        # Evolution loop
        for generation in range(self.generations):
            # Rank routes
            ranked_pop = self.rank_routes(population)

            # Track best fitness
            best_fitness = ranked_pop[0][1]
            self.fitness_history.append(1 / best_fitness)  # Convert back to distance

            # Selection
            selection_results = self.selection(ranked_pop)
            mating_pool = [population[i] for i in selection_results]

            # Breeding
            children = self.breed_population(mating_pool)

            # Mutation
            mutated_pop = self.mutate_population(children)
            population = mutated_pop

            # Progress update
            if generation % 100 == 0:
                print(f"Generation {generation}: Best distance = {1/best_fitness:.2f}")

        # Final result
        final_ranked = self.rank_routes(population)
        best_route_index = final_ranked[0][0]
        best_route = population[best_route_index]
        best_distance = self.calculate_route_distance(best_route)

        print(f"Final best distance: {best_distance:.2f}")
        return best_route, best_distance

    def plot_evolution(self):
        """Plot the evolution of fitness over generations"""
        if not self.fitness_history:
            print("No evolution history to plot. Run solve() first.")
            return
            
        plt.figure(figsize=(10, 6))
        plt.plot(self.fitness_history)
        plt.title('Genetic Algorithm Evolution')
        plt.xlabel('Generation')
        plt.ylabel('Best Distance')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
    
    def get_algorithm_name(self) -> str:
        """Get algorithm name"""
        return "Genetic Algorithm" 
