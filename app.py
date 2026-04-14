from flask import Flask, render_template, request
import random
from deap import base, creator, tools
from fitness import fitness_function

app = Flask(__name__)

# GA setup (define once)
creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Individual", list, fitness=creator.FitnessMax)

toolbox = base.Toolbox()

def run_ga(num_classes, num_subjects, num_teachers, num_rooms):

    classes = [f"C{i}" for i in range(1, num_classes+1)]
    subjects = [f"S{i}" for i in range(1, num_subjects+1)]
    teachers = [f"T{i}" for i in range(1, num_teachers+1)]
    rooms = [f"R{i}" for i in range(1, num_rooms+1)]
    timeslots = list(range(1, 6))

    def create_slot():
        return (
            random.choice(classes),
            random.choice(subjects),
            random.choice(teachers),
            random.choice(rooms),
            random.choice(timeslots)
        )

    toolbox.register("individual", tools.initRepeat, creator.Individual, create_slot, n=10)
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)

    def evaluate(individual):
        return (fitness_function(individual),)

    toolbox.register("evaluate", evaluate)
    toolbox.register("mate", tools.cxTwoPoint)
    toolbox.register("mutate", tools.mutShuffleIndexes, indpb=0.2)
    toolbox.register("select", tools.selTournament, tournsize=3)

    population = toolbox.population(n=50)

    for gen in range(40):
        offspring = toolbox.select(population, len(population))
        offspring = list(map(toolbox.clone, offspring))

        for c1, c2 in zip(offspring[::2], offspring[1::2]):
            toolbox.mate(c1, c2)

        for mutant in offspring:
            toolbox.mutate(mutant)

        for ind in offspring:
            ind.fitness.values = toolbox.evaluate(ind)

        population = offspring

    best = max(population, key=lambda x: x.fitness.values)

    return best, fitness_function(best)

# Home page (form)
@app.route("/")
def home():
    return render_template("index.html")

# Result page
@app.route("/generate", methods=["POST"])
def generate():
    try:
        num_classes = int(request.form["classes"])
        num_subjects = int(request.form["subjects"])
        num_teachers = int(request.form["teachers"])
        num_rooms = int(request.form["rooms"])

        # Backend validation
        if num_classes <= 0 or num_subjects <= 0 or num_teachers <= 0 or num_rooms <= 0:
            return "❌ Invalid input: values must be greater than 0"

        if num_teachers < num_subjects:
            return "❌ Not enough teachers for subjects"

        if num_rooms < num_classes:
            return "❌ Not enough rooms for classes"

        timetable, fitness = run_ga(num_classes, num_subjects, num_teachers, num_rooms)

        return render_template("result.html", timetable=timetable, fitness=fitness)

    except:
        return "❌ Invalid input format"

if __name__ == "__main__":
    app.run(debug=True)