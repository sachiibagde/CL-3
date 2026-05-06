import random
import math
from deap import base, creator, tools, algorithms
import multiprocessing
# Fitness Function
def eval_function(individual):
    x = individual[0]
    return (x * math.sin(x),)

# DEAP Setup
creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Individual", list, fitness=creator.FitnessMax)

toolbox = base.Toolbox()
toolbox.register("attr_float", random.uniform, 0, 10)
toolbox.register("individual", tools.initRepeat, creator.Individual, toolbox.attr_float, 1)
toolbox.register("population", tools.initRepeat, list, toolbox.individual)

toolbox.register("evaluate", eval_function)
toolbox.register("mate", tools.cxBlend, alpha=0.5)
toolbox.register("mutate", tools.mutGaussian, mu=0, sigma=1, indpb=0.2)
toolbox.register("select", tools.selTournament, tournsize=3)

# MAIN FUNCTION
def main():
    population = toolbox.population(n=50)

    ngen = 20
    cxpb = 0.5
    mutpb = 0.2

    print("Starting Evolution...\n")

    for gen in range(ngen):
        offspring = algorithms.varAnd(population, toolbox, cxpb, mutpb)

        fits = toolbox.map(toolbox.evaluate, offspring)

        for fit, ind in zip(fits, offspring):
            ind.fitness.values = fit

        population = toolbox.select(offspring, k=len(population))

        best = tools.selBest(population, 1)[0]
        print(f"Generation {gen+1}: Best = {best[0]:.4f}, Fitness = {best.fitness.values[0]:.4f}")

    return population

# ENTRY POINT (VERY IMPORTANT)
if __name__ == "__main__":
    multiprocessing.freeze_support()   # for Windows

    pool = multiprocessing.Pool()
    toolbox.register("map", pool.map)

    final_pop = main()

    best = tools.selBest(final_pop, 1)[0]
    print("\nBest Solution Found:")
    print("x =", best[0])
    print("fitness =", best.fitness.values[0])

    pool.close()
    pool.join()