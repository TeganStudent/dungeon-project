import random
import pickle

def title_screen(save):
    print("===== TEGAN'S DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                print("New Game Start\n")
                
                return choice
                break
            elif choice == 2:
                print("Load Game\n")
                with open("dungeon_save.dat", "rb") as file:
                    save = pickle.load(file)
                return choice
                break
            elif choice == 3:
                print("Bye!")
                return choice
                break
            else:
                print("Invalid Number.")
        except:
            print("Input must be a number!")
    
def main():
    save = []
    start = title_screen(save)
    

if __name__ == "__main__":
    main()
