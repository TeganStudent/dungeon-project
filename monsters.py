import random
import pickle

def encounter():
    #monster = [monster name, health, min attack, max attack, turns]
    goblin = ["Goblin", 20, 3, 8, 1]
    skeleton = ["Skeleton", 30, 5, 10, 1]
    orc = ["Orc", 40, 7, 12, 1]
    encounter_val = random.randint(1, 100)
    if encounter_val <= 45:
        return goblin
    elif encounter_val <= 80:
        return skeleton
    elif encounter_val <= 100:
        return orc

def final_boss():
    hydra = ["Hydra", 100, 4, 9, 1]  #The Hydra has a special gimick. The more it gets hit, the more turns it gets.
    return hydra
