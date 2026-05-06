import numpy as np
import random
# Generate Synthetic Structural Data
# 0 = Undamaged, 1 = Damaged
def generate_data(samples=100):
    X = []
    y = []

    for _ in range(samples):
        # Undamaged (low vibration, low stress)
        if random.random() < 0.5:
            vibration = random.uniform(0, 3)
            stress = random.uniform(0, 3)
            label = 0
        else:
            # Damaged (high vibration, high stress)
            vibration = random.uniform(4, 8)
            stress = random.uniform(4, 8)
            label = 1

        X.append([vibration, stress])
        y.append(label)

    return np.array(X), np.array(y)

# Fitness Function (Accuracy)
def fitness(antibody, X, y):
    predictions = []

    for sample in X:
        # simple linear classifier: w1*x1 + w2*x2 > threshold
        val = antibody[0]*sample[0] + antibody[1]*sample[1]
        pred = 1 if val > antibody[2] else 0
        predictions.append(pred)

    accuracy = np.mean(np.array(predictions) == y)
    return accuracy

# Initialize Population
# antibody = [w1, w2, threshold]
def init_population(size):
    return [np.random.uniform(-1, 1, 3) for _ in range(size)]

# Clone + Mutation
def clone_and_mutate(selected, clone_factor=5):
    clones = []
    for ab in selected:
        for _ in range(clone_factor):
            clone = ab.copy()
            mutation = np.random.normal(0, 0.2, size=3)
            clone += mutation
            clones.append(clone)
    return clones

# Select Best Antibodies
def select_best(population, X, y, k=5):
    scored = [(ab, fitness(ab, X, y)) for ab in population]
    scored.sort(key=lambda x: x[1], reverse=True)
    return [ab for ab, _ in scored[:k]], scored[0]

# AIPR Training (Clonal Selection)
def train_AIPR(X, y, generations=20, pop_size=20):
    population = init_population(pop_size)

    for gen in range(generations):
        selected, best = select_best(population, X, y)

        print(f"Generation {gen+1} Best Accuracy: {best[1]:.2f}")

        clones = clone_and_mutate(selected)

        # New random antibodies (diversity)
        new_random = init_population(5)

        population = selected + clones + new_random

    final_selected, best = select_best(population, X, y)
    return best

# Testing Function
def test_model(best_ab, X, y):
    acc = fitness(best_ab, X, y)
    print("\nFinal Test Accuracy:", acc)

# MAIN EXECUTION
X, y = generate_data(200)

best_antibody = train_AIPR(X, y)

print("\nBest Antibody (Model):", best_antibody[0])

test_model(best_antibody[0], X, y)