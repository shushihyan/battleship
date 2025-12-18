from src.utils import (
    is_valid_coordinate,
    parse_coordinate,
    is_valid_ship
)
from src.gameplay import print_board


def input_ship(existing_ships):
    ship_of_player = input("write your ship").strip()
    ship_of_player_part = ship_of_player.split()

    result = set()
    for ship in ship_of_player_part:
        if not is_valid_coordinate(ship):
            print("invalid coordinate")
            return None
        parsed = parse_coordinate(ship)
        result.add(parsed)

    if is_valid_ship(result, existing_ships) is False:
            print("invalid ship")
            return None
    return result

def input_all_ships():
    ships_sizes = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
    ships = []

    for size in ships_sizes:
        while True:
            print("\nYour current board:")
            ship_cells = set().union(*ships) if ships else set()
            print_board(ship_cells, set(), show_ships=True)
            print(f"Place ship of size {size}")

            new_ship = input_ship(ships)
            if new_ship is None:
                continue
            if len(new_ship) != size:
                print("wrong ship size")
                continue

            ships.append(new_ship)
            break
    return ships
