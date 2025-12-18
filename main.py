from src.ship_input import input_all_ships
from src.bot_generation import generate_bot_ships
from src.gameplay import shoot, all_ships_sunk
from src.utils import parse_coordinate, is_valid_coordinate
from src.gameplay import shoot, print_board
import random


def main():
    player_ships = input_all_ships()
    player_ship_cells = set().union(*player_ships)  
    bot_ships = generate_bot_ships()
    bot_ship_cells = set().union(*bot_ships)
    player_shots = set() 
    bot_shots = set()

    while True: 
        
        while True:
            coord = input("write ship coordinate").strip().upper() 
            if not is_valid_coordinate(coord):
                print("invalid coordinate")
                continue

            target = parse_coordinate(coord) 
            result = shoot(bot_ships, player_shots, target)
            print(result)

            print("\nEnemy board:")
            print_board(bot_ship_cells, player_shots)

            if result == "hit":
                print("You hit a ship! Shoot again.")
                continue

            if result == "repeat":
                continue
            break

        if all_ships_sunk(bot_ships):
            print("You win!")
            break

       
        while True:
            bot_target = (random.randint(0, 9), random.randint(0, 9))
            bot_result = shoot(player_ships, bot_shots, bot_target)
            print("Bot:", bot_result)

            print("\nYour board:")
            print_board(player_ship_cells, bot_shots, show_ships=True)

            if bot_result == "hit":
                continue
            if bot_result == "repeat":
                continue
            break

        if all_ships_sunk(player_ships):
            print("Bot wins!")
            break

if __name__ == "__main__":
    main()
