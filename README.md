
# Legendary Adventure Game

## Description
The "Legendary Adventure Game" is an interactive text-based adventure game where players embark on a journey through different worlds filled with enemies and challenges. Players will explore various locations, equip weapons, and engage in battles. The game is designed for fun, allowing the player to make choices that influence the outcome of their adventure.

## Features
- **World Exploration**: Choose from three unique worlds: Land, Cave, and Hall, each offering a variety of encounters.
- **Weapon Selection**: Start with a random weapon and have the option to change it during the game.
- **Battle Mechanics**: Prepare for random battles against different enemies, where the outcome is determined randomly.
- **Replayability**: The game offers a replay option, allowing players to embark on new adventures after completing one.

## Gameplay
1. **Start the Game**: The player is welcomed and prompted to enter a name.
2. **Choose a World**: The player selects one of three worlds to explore.
3. **Weapon Equip**: The player is equipped with a random weapon, with the option to change it.
4. **Random Encounter**: Depending on the world chosen, a random encounter occurs (e.g., battle or action).
5. **Battle**: If in the Land or Cave, a battle ensues with a random result.
6. **Game Over**: Once the encounter is completed, the game ends and offers the option to replay.

## Installation
1. Ensure Python 3.x is installed on your system.
2. Download or clone the repository containing this script.
3. Run the game by executing the `game.py` script.

```bash
python game.py
```

## Dependencies
- **Python 3.x**: The game is built using Python and uses the standard libraries `time` and `random`.

## How to Play
- Start the game by running the `game.py` script.
- Enter your hero's name when prompted.
- Choose one of the three available worlds to explore by typing the corresponding number or world name.
- The game will display a random encounter based on your choice.
- After an encounter, you can switch weapons and proceed with the adventure.
- The game will present a random outcome of the battle if applicable, and then offer to replay.

## Example Game Flow:
```
Welcome, brave hero, to the Legendary Adventure Game!
Your journey will take you through mysterious lands full of danger and secrets...
Think wisely before each choice, as your fate depends on it.

Enter your hero name:
[Player Input] → "Hero"

Choose the world you want to explore:
1. Land
2. Cave
3. Hall
[Player Input] → "2" (Cave)

You are equipped with a weapon:
Axe

Do you want to switch your weapon? (yes/no)
[Player Input] → "yes"
You found a new weapon: Sword

You now enter the Cave with your Sword...
Suddenly, you encounter a Goblin!

Prepare for battle!
Result of the fight: You Win

Game Over
Would you like to play again? (y/n): y
```

## Contributing
Feel free to fork this repository and submit pull requests with improvements or bug fixes. Suggestions and contributions are welcome!

## License
This project is licensed under the MIT License.
