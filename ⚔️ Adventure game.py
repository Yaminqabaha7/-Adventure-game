import time
import random


# -------------------------------
#   Game Data
# -------------------------------
WORLDS = ['Land', 'Cave', 'Hall']
WEAPONS = ['Wand', 'Sword', 'Bow', 'Axe']
LAND_ENEMIES = ['Dragon', 'Knight', 'Wizard', 'Spider']
CAVE_ENEMIES = ['Goblin', 'Bat', 'Skel', 'Troll']
HALL_ACTS = ['Read', 'Train', 'Search', 'Rest']
BATTLE_RESULTS = ['Win', 'Lose']


# -------------------------------
#   Functions
# -------------------------------
def valid_input(prompt, options):
    """Loop until user gives a valid input."""
    while True:
        option = input(prompt).lower()
        if option in options:
            return option
        print(f'Option "{option}" is invalid. Try again!\n')


def get_user_encounter(user_choice):
    """Print a random encounter based on the chosen world."""
    if user_choice == 'Land':
        print(random.choice(LAND_ENEMIES))
    elif user_choice == 'Cave':
        print(random.choice(CAVE_ENEMIES))
    elif user_choice == 'Hall':
        print(random.choice(HALL_ACTS))


def print_sleep(msg, seconds):
    """Print a message, then sleep."""
    print(msg + '\n')
    time.sleep(seconds)


def change_weapon():
    """Ask the user if they want to switch weapons."""
    change_request = input('Do you want to switch your weapon? (yes/no)\n')
    if change_request.lower() == 'yes':
        weapon_chosen = random.choice(WEAPONS)
        print("You found a new weapon:", weapon_chosen)
        return weapon_chosen
    return None


# -------------------------------
#   Game Loop
# -------------------------------
retry_game = 'y'

while retry_game == 'y':
    print_sleep('Welcome, brave hero, to the Legendary Adventure Game!', 2)
    print_sleep(
        'Your journey will take you through mysterious lands full of '
        'danger and secrets...', 2
    )
    print_sleep(
        'Think wisely before each choice, as your fate depends on it.', 2
    )

    name = input('Enter your hero name: \n')
    time.sleep(1)

    print('Choose the world you want to explore:\n')
    time.sleep(1)
    for world in WORLDS:
        print(world)
        time.sleep(1)

    choice_map = {
        '1': 'Land', 'land': 'Land', 'l': 'Land',
        '2': 'Cave', 'cave': 'Cave', 'c': 'Cave',
        '3': 'Hall', 'hall': 'Hall', 'h': 'Hall'
    }

    user_input = valid_input(
        'Type [1 or Land (L)]\n'
        'Type [2 or Cave (C)]\n'
        'Type [3 or Hall (H)]\n',
        choice_map.keys()
    )
    choice = choice_map[user_input]

    time.sleep(2)
    print("You are equipped with a weapon:")
    weapon_chosen = random.choice(WEAPONS)
    print(weapon_chosen)

    new_weapon = change_weapon()
    if new_weapon:
        weapon_chosen = new_weapon

    print(f'\nYou now enter the {choice} with your {weapon_chosen}...')
    time.sleep(2)
    print('Suddenly, you encounter...')
    get_user_encounter(choice)

    if choice in ['Land', 'Cave']:
        time.sleep(2)
        print_sleep('Prepare for battle!', 2)
        print('Result of the fight: You ' + random.choice(BATTLE_RESULTS))

    time.sleep(2)
    print('\nGame Over')
    retry_game = input('Would you like to play again? (y/n): ').lower()
