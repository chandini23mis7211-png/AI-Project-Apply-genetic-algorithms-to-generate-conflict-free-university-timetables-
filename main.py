import random
from deap import base, creator, tools
from fitness import fitness_function

# Sample data
classes = ["CSE-A", "CSE-B"]
subjects = ["Math", "Physics", "CS"]
teachers = ["T1", "T2", "T3"]
rooms = ["R1", "R2"]
timeslots = [1, 2, 3, 4, 5]

# Create GA structure
creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Individual", list, fitness=creator.FitnessMax)

toolbox = base.Toolbox()

# Create one slot (gene)
def create_slot():
    return (
        random.choice(classes),
        random.choice(subjects),
        random.choice(teachers),
        random.choice(rooms),
        random.choice(timeslots)
    )

# Individual = timetable
toolbox.register("individual", tools.initRepeat, creator.Individual, create_slot, n=10)
toolbox.register("population", tools.initRepeat, list, toolbox.individual)

# Evaluation
def evaluate(individual):
    return (fitness_function(individual),)

toolbox.register("evaluate", evaluate)

# GA operations
toolbox.register("mate", tools.cxTwoPoint)
toolbox.register("mutate", tools.mutShuffleIndexes, indpb=0.2)
toolbox.register("select", tools.selTournament, tournsize=3)

# Run algorithm
population = toolbox.population(n=50)

for gen in range(50):
    offspring = toolbox.select(population, len(population))
    offspring = list(map(toolbox.clone, offspring))

    # Crossover
    for c1, c2 in zip(offspring[::2], offspring[1::2]):
        toolbox.mate(c1, c2)

    # Mutation
    for mutant in offspring:
        toolbox.mutate(mutant)

    # Evaluate
    for ind in offspring:
        ind.fitness.values = toolbox.evaluate(ind)

    population = offspring

# Best solution
best = max(population, key=lambda x: x.fitness.values)

# Display timetable nicely
print("\nFINAL TIMETABLE:\n")
print("Time | Class | Subject | Teacher | Room")
print("----------------------------------------")

for slot in best:
    print(f"{slot[4]}    | {slot[0]}   | {slot[1]}   | {slot[2]}   | {slot[3]}")

print("\nFitness:", fitness_function(best))