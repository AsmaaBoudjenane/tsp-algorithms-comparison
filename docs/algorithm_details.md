# 📖 Algorithm Details

This document provides a detailed explanation of the algorithms implemented in this project for solving the **Traveling Salesman Problem (TSP)**.  
Each method has different trade-offs between solution quality, runtime, and scalability.

---

## 1. Brute Force

- **Type**: Exact algorithm  
- **Idea**: Enumerate all possible permutations of cities and choose the shortest one.  
- **Complexity**: `O(n!)` (factorial time)  
- **Advantages**:
  - Always finds the true optimal solution  
- **Disadvantages**:
  - Only feasible for very small problems (≤10 cities)  

---

## 2. Nearest Neighbor (NN)

- **Type**: Greedy heuristic  
- **Idea**: Start from a city, repeatedly visit the nearest unvisited city until all are visited.  
- **Complexity**: `O(n²)`  
- **Advantages**:
  - Very fast and simple to implement  
  - Provides a quick approximation  
- **Disadvantages**:
  - Can get stuck in poor local solutions  
  - Quality decreases as the number of cities increases  

---

## 3. Genetic Algorithm (GA)

- **Type**: Metaheuristic inspired by natural selection  
- **Idea**:
  - Maintain a population of candidate tours  
  - Evolve them through selection, crossover, and mutation  
  - Keep best routes across generations  
- **Complexity**: Roughly `O(g × p × n²)`  
  - `g`: number of generations  
  - `p`: population size  
  - `n`: number of cities  
- **Advantages**:
  - Produces high-quality solutions  
  - Can escape local minima  
- **Disadvantages**:
  - Requires careful tuning of parameters  
  - Slower than greedy methods  

---

## 4. Simulated Annealing (SA)

- **Type**: Metaheuristic inspired by metallurgy (cooling metals)  
- **Idea**:
  - Start with a random route  
  - Iteratively make small changes (swaps)  
  - Accept worse solutions with a probability that decreases over time (controlled by a “temperature”)  
- **Complexity**: `O(k × n²)` where `k` is number of iterations  
- **Advantages**:
  - Can escape local minima  
  - Flexible and often finds near-optimal solutions  
- **Disadvantages**:
  - Sensitive to cooling schedule and temperature parameters  

---

## 5. 2-opt Local Search

- **Type**: Local search heuristic  
- **Idea**:
  - Start with an initial route (e.g., from NN)  
  - Iteratively improve it by swapping two edges if it reduces total distance  
- **Complexity**: `O(n²)` per iteration  
- **Advantages**:
  - Simple and effective at improving existing routes  
  - Often used as a post-processing step after other heuristics  
- **Disadvantages**:
  - Can get stuck in local minima  
  - Solution depends on the starting route  

---

## 🔑 Summary

- **Brute Force** → Best for very small problems (true optimal).  
- **Nearest Neighbor** → Fast but not accurate.  
- **Genetic Algorithm** → High-quality, flexible, but slower.  
- **Simulated Annealing** → Balances exploration and exploitation.  
- **2-opt** → Good for polishing existing solutions.  

Together, these algorithms illustrate the spectrum from **exact** → **greedy** → **metaheuristic** → **local search** approaches in TSP solving.

---
