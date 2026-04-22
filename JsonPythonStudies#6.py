 #JSON Python Studies #6

import json

#open pokedox
with open('pokedex.json', 'r') as in_file:
    pokedex = json.load(in_file)

#gets all pokemon of a specific type, stores the name with list comprehension

#calls all types of pokemon
def get_pokemon(type="all"):
    if type == "all":
        names = [p['name'] for p in pokedex['pokemon']]
    else:
        names = [p['name'] for p in pokedex['pokemon'] if type in p['type']]
    return names


def list_all():
    print("\n")
    names = get_pokemon() #ERROR
    for i, name in enumerate(names):
        print(f"{i + 1}: {name}")
    print("\n")

#lists each pokemon by type
def list_by_type():
    print("\n")
    poke_type = input("Give a type: ")
    names = get_pokemon(poke_type)
    print(f"{poke_type} pokemon:")
    for i, name in enumerate(names):
        print(f"{i + 1}: {name}")
    print("\n")

def display_pokemon():

def get_evolutions():


#creating a main user interface
def user_interface():
    print("********* POKEDEX **********\n")
    while True:
        #tasks/options in the game
        print("____MENU_____")
        print("1: List all pokemon")
        print("2: List pokemon by type")
        print("3: Get a pokemon")
        print("0: Quit")

        choice = input("Make a selection: ")

        #making a selection, and going with an option when it's selected
        if choice == "1":
            list_all() 
        elif choice == "2":
            list_by_type()
        elif choice == "3":
            display_pokemon()
        elif choice == "4":
            get_evolutions()
        elif choice == "0":
            break
        else:
            print("Invalid Selection!")

#main body calling the interface 
user_interface()


