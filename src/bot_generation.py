import random

from src.utils import is_valid_ship


def generate_bot_ships():
    ship_sizes = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
    ships = []
    for size in ship_sizes:
        while True:
            direction = random.choice(["H", "V"])
            if direction == "H":
                row = random.randint(0, 9)
                col = random.randint(0, 10 - size)
            else:
                row = random.randint(0, 10 - size)
                col = random.randint(0, 9)

            new_ship = set()
            for i in range(size):
                if direction == "H":
                    new_ship.add((row, col + i))
                else:
                    new_ship.add((row + i, col))

            if not is_valid_ship(new_ship, ships):
                continue

            ships.append(new_ship)
            break
    return ships