import random
import pickle
import sys
import monsters



name = input("Enter your name: ")
health = 100
gold = 0
rooms = 0
inventory = ["Healing Potion", "Healing Potion"]
save = [name, health, gold, rooms, inventory]
print(f"{name}, you were once the ruler of this land.")
print(f"A violent mutiny has taken place in the grounds that were once your's.")
print(f"Ventrue down, and take back what is rightfully yours\n")

enemy = monsters.encounter()

def lose(save):
    print("===========================")
    print("        Game Over...       ")
    print("===========================")
    print(f"{save[0]} was defeted...")
    print(f"Rooms Explored: {save[3]}")
    print(f"Total Gold: {save[2]}")
    print("You may have fallen now, but you can always get back up!\n")

def battle(save, inventory, enemy):
    print(f"The {enemy[0]} attacks you!")
    while True:
        print(f"Your health: {save[1]}")
        print(f"{enemy[0]} health: {enemy[1]}")
        print("1. Attack")
        print("2. Use Potion")
        print("3. Run Away")
        while True:
            try:
                choice = int(input("Enter your choice: "))
                print()
                if choice == 1:
                    p_attack = random.randint(8, 15)
                    enemy[1] -= p_attack
                    print(f"You attack the {enemy[0]} for {p_attack} damage!")
                    if enemy[0] == "hydra":
                        enemy[4] += 1
                    break
                elif choice == 2:
                    if len(inventory) > 0:
                        inventory.pop(0)
                        save[1] += 25
                        if save[1] > 100:
                            save[1] = 100
                        print("You used a Healing Potion!")
                        break
                    else:
                        print("You have no more Potions!")
                elif choice == 3:
                    if enemy[0] == "hydra":
                        print("Escape failed!")
                        break
                    escape = random.randint(1,2)
                    if escape == 1:
                        print("Escape failed!")
                        break
                    else:
                        print("Escaped successfully!\n")
                        return
            except:
                print("Input must be a number!")
        if enemy[1] <= 0:
            print(f"The {enemy[0]} has been defeted!")
            break
        else:
            for i in range(0, enemy[4]):
                e_attack = random.randint(enemy[2], enemy[3])
                save[1] -= e_attack
                print(f"The {enemy[0]} attacks you for {e_attack} damage!")
            if save[1] <= 0:
                print("You were defeted...\n")
                lose(save)
                
    save[2] += 10
    print("You earned 10 gold!\n")

battle(save, enemy)
