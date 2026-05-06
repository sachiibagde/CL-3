import random
import math
# Objective Function (to optimize)
# Example: maximize f(x) = x * sin(x)
def fitness_function(x):
    return x * math.sin(x)

# Generate initial population
def generate_population(size, lower, upper):
    return [random.uniform(lower, upper) for _ in range(size)]

# Evaluate fitness
def evaluate(population):
    return [(x, fitness_function(x)) for x in population]

# Select best antibodies
def select_best(evaluated, n):
    evaluated.sort(key=lambda x: x[1], reverse=True)  # maximize
    return evaluated[:n]

# Clone selected antibodies
def clone(selected, clone_factor):
    clones = []
    for x, _ in selected:
        for _ in range(clone_factor):
            clones.append(x)
    return clones

# Mutation (inverse proportional to fitness)
def mutate(clones, lower, upper):
    mutated = []
    for x in clones:
        mutation = random.uniform(-1, 1)
        new_x = x + mutation
        new_x = max(min(new_x, upper), lower)  # keep in bounds
        mutated.append(new_x)
    return mutated

# Replace worst individuals
def replace_population(population, mutated, size):
    combined = population + mutated
    evaluated = evaluate(combined)
    evaluated.sort(key=lambda x: x[1], reverse=True)
    return [x for x, _ in evaluated[:size]]

# Clonal Selection Algorithm
def clonal_selection(pop_size=10, generations=20, lower=0, upper=10):
    population = generate_population(pop_size, lower, upper)

    for gen in range(generations):
        evaluated = evaluate(population)
        best = select_best(evaluated, 3)

        print(f"Generation {gen+1}: Best = {best[0]}")

        clones = clone(best, clone_factor=5)
        mutated = mutate(clones, lower, upper)

        population = replace_population(population, mutated, pop_size)

    final = evaluate(population)
    best_solution = max(final, key=lambda x: x[1])

    return best_solution

# Run Algorithm
best = clonal_selection()

print("\nBest Solution Found:")
print("x =", best[0])
print("fitness =", best[1])