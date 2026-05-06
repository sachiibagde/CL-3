import numpy as np
import random
# Distance Matrix (Example Cities)
distances = np.array([
    [0, 2, 9, 10],
    [1, 0, 6, 4],
    [15, 7, 0, 8],
    [6, 3, 12, 0]
])

num_cities = len(distances)

# Parameters
num_ants = 10
num_iterations = 50
alpha = 1       # pheromone importance
beta = 2        # distance importance
evaporation = 0.5
Q = 100         # pheromone deposit factor

# Initialize pheromones
pheromone = np.ones((num_cities, num_cities))

# Calculate probability
def probability(from_city, visited):
    probs = []
    for to_city in range(num_cities):
        if to_city not in visited:
            tau = pheromone[from_city][to_city] ** alpha
            eta = (1 / distances[from_city][to_city]) ** beta
            probs.append(tau * eta)
        else:
            probs.append(0)

    total = sum(probs)
    return [p / total if total != 0 else 0 for p in probs]

# Construct solution
def construct_solution():
    start = random.randint(0, num_cities - 1)
    tour = [start]

    while len(tour) < num_cities:
        probs = probability(tour[-1], tour)
        next_city = np.random.choice(range(num_cities), p=probs)
        tour.append(next_city)

    tour.append(start)  # return to start
    return tour

# Calculate tour length
def tour_length(tour):
    length = 0
    for i in range(len(tour) - 1):
        length += distances[tour[i]][tour[i + 1]]
    return length

# Update pheromones
def update_pheromone(all_tours):
    global pheromone

    pheromone *= (1 - evaporation)

    for tour in all_tours:
        length = tour_length(tour)
        for i in range(len(tour) - 1):
            a, b = tour[i], tour[i + 1]
            pheromone[a][b] += Q / length

# Main ACO Algorithm
best_tour = None
best_length = float('inf')

for iteration in range(num_iterations):
    all_tours = []

    for ant in range(num_ants):
        tour = construct_solution()
        all_tours.append(tour)

        length = tour_length(tour)
        if length < best_length:
            best_length = length
            best_tour = tour

    update_pheromone(all_tours)

    print(f"Iteration {iteration+1}: Best Length = {best_length}")

# Result
print("\nBest Tour:", best_tour)
print("Shortest Distance:", best_length)