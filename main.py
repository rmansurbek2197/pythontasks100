class RandomMissionGenerator:
    def __init__(self):
        self.missions = []
        self.targets = ["Planet 1", "Planet 2", "Planet 3", "Planet 4", "Planet 5"]
        self.objectives = ["Collect Data", "Rescue Crew", "Destroy Enemy Base", "Steal Technology", "Defend Outpost"]
        self.difficulties = ["Easy", "Medium", "Hard", "Extreme"]

    def generate_mission(self):
        target = random.choice(self.targets)
        objective = random.choice(self.objectives)
        difficulty = random.choice(self.difficulties)
        return f"Mission: {objective} on {target} with difficulty {difficulty}"

    def add_mission(self, mission):
        self.missions.append(mission)

    def view_missions(self):
        for i, mission in enumerate(self.missions):
            print(f"Misson {i+1}: {mission}")

import random

generator = RandomMissionGenerator()
for _ in range(10):
    generator.add_mission(generator.generate_mission())

generator.view_missions()

class Mission:
    def __init__(self, target, objective, difficulty):
        self.target = target
        self.objective = objective
        self.difficulty = difficulty

    def __str__(self):
        return f"Mission: {self.objective} on {self.target} with difficulty {self.difficulty}"

class MissionGenerator:
    def __init__(self):
        self.missions = []

    def generate_mission(self):
        target = random.choice(generator.targets)
        objective = random.choice(generator.objectives)
        difficulty = random.choice(generator.difficulties)
        return Mission(target, objective, difficulty)

    def add_mission(self, mission):
        self.missions.append(mission)

    def view_missions(self):
        for i, mission in enumerate(self.missions):
            print(f"Misson {i+1}: {mission}")

generator2 = MissionGenerator()
for _ in range(10):
    generator2.add_mission(generator2.generate_mission())

generator2.view_missions()

def generate_random_mission():
    target = random.choice(generator.targets)
    objective = random.choice(generator.objectives)
    difficulty = random.choice(generator.difficulties)
    return f"Mission: {objective} on {target} with difficulty {difficulty}"

for _ in range(10):
    print(generate_random_mission())