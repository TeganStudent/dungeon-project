import random
import pickle
import sys
import monsters

#title_screen() passes the choice to the main() function
def title_screen():
    print("===== TEGAN'S DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                return choice
                break
            elif choice == 2:
                return choice
                break
            elif choice == 3:
                return choice
                break
            else:
                print("Invalid Number.")
        except:
            print("Input must be a number!")

#if the player survives room 10
def win(save):
    print("================================")
    print("        CONGRATULATIONS!       ")
    print("================================")
    print(f"{save[0]} has escaped!")
    print(f"Rooms Explored: {save[3]}")
    print(f"Remaining Health: {save[1]}")
    print(f"Total Gold: {save[2]}")
    print("You Win!\n")

#if the player's Health reaches 0 in battle
def lose(save):
    print("===========================")
    print("        Game Over...       ")
    print("===========================")
    print(f"{save[0]} was defeted...")
    print(f"Rooms Explored: {save[3]}")
    print(f"Total Gold: {save[2]}")
    
    print("You may have fallen now, but you can always get back up!\n")

#if explore passes this event, a battle with a random monster will start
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
                    if enemy[0] == "Hydra":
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
                    if enemy[0] == "Hydra":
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
                return
                
    save[2] += 10
    print("You earned 10 gold!\n")

#explore increments the room count and causes an event to occure
#in the tenth room, the player will always fight the Hydra
def explore(save, inventory):
    print("You enter the next room...")
    save[3] += 1
    if save[3] == 10:
        enemy = monsters.final_boss()
        battle(save, inventory, enemy)
    else:
        event = random.randint(1, 100)
        if event <= 40:
            enemy = monsters.encounter()
            battle(save, inventory, enemy)
        elif event <= 70:
            treasure = random.randint(10, 30)
            print("You discover a treasure chest!")
            print(f"You found {treasure} gold!")
            save[2] += treasure
            print(f"Total Gold: {save[2]}\n")
        elif event <= 90:
            item = "Healing Potion"
            inventory.append(item)
            print(f"You discovered a {item}")
            print(f"A {item} has been added to your inventory.\n")
        elif event <= 100:
            print("You enter a dark, empty room.")
            print("There is nothing here.\n")

#view shows the player's inventory
def view(save, inventory):
    print("====== INVENTORY ======")
    for i, item in enumerate(inventory):
        print(f"{i +1}. {item}")
    print(f"Total Items: {len(inventory)}")
    print()

#heal consumes a healing potion from the players inventory
def heal(save, inventory):
    if len(inventory) > 0:
        print(f"You used a {inventory[0]}!")
        inventory.pop(0)
        health = save[1]
        new_health = 25
        save[1] += 25
        if save[1] > 100:
            save[1] = 100
            new_health = 100 - health
        print(f"Health restored: {new_health}")
        print(f"Current Health: {save[1]}")
        print(f"Healing Potions Remaining: {len(inventory)}\n")
    else:
        print("You have no Potions!\n")

#save_game writes to the dungeon_save.dat file
def save_game(save, inventory):
    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(save, file)
    print("Game Saved!\n")

#The load_game function is where the dungeon game primarily takes place
def load_game(save, inventory):
    while True:
        if save[1] <= 0:
            return
        if save[3] == 10:
            win(save)
            return
        print("====== MAIN MENU ======")
        print(f"Player: {save[0]}")
        print(f"Health: {save[1]} / 100")
        print(f"Gold: {save[2]}")
        print(f"Rooms Explored: {save[3]} / 10")
        print("1. Explore Next Room")
        print("2. View Inventory")
        print("3. Use Healing Potion")
        print("4. Save Game")
        print("5. Quit Game")
        while True:
            try:
                choice = int(input("Enter your choice: "))
                print()
                break
            except:
                print("Input must be a number!")
        if choice == 1:
            explore(save, inventory)
        elif choice == 2:
            view(save, inventory)
        elif choice == 3:
            heal(save, inventory)
        elif choice == 4:
            save_game(save, inventory)
        elif choice == 5:
            print("Are you use you would like to quit game?")
            end_game = input("Any unsaved progress will be lost. (y/n): ")
            if end_game.lower() == "y":
                print("Bye!")
                sys.exit()
        else:
            print("Number must be one of the listed options.")

def new_game():
    name = input("Enter your name: ")
    health = 100
    gold = 0
    rooms = 0
    inventory = []
    save = [name, health, gold, rooms, inventory]
    print(f"{name}, you were once the ruler of this land.")
    print(f"A violent mutiny has taken place in the grounds that were once your's.")
    print(f"Ventrue down, and take back what is rightfully yours\n")
    return save, inventory

#The main() function controls the title screan options
def main():
    while True:
        start = title_screen()
        if start == 1:
            print("New Game Start")
            save, inventory = new_game()
            load_game(save, inventory)
        if start == 2:
            try:
                with open("dungeon_save.dat", "rb") as file:
                    save = pickle.load(file)
                print(f"Loading {save[0]}'s game.\n")
                inventory = [save[4]]
                load_game(save, inventory)
            except FileNotFoundError:
                print("No save data detected. Starting new game.")
                save = new_game()
                load_game(save, inventory)
        if start == 3:
            print("Bye!")
            sys.exit()

if __name__ == "__main__":
    main()
