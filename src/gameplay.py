def shoot(ships, shots, target):
    if target in shots:
        return "repeat"
    shots.add(target)
    for ship in ships:
        if target in ship:
            ship.remove(target)
            if len(ship) == 0:
                return "sunk"
            return "hit"
    return "miss"


def print_board(ship_cells, shots, show_ships = False):
    board = [["." for _ in range(10)] for _ in range(10)]
    letters = [chr(ord("A") + i) for i in range(10)]

    for (r, c) in shots:
        if (r, c) in ship_cells:
            board[r][c] = "X"
        else:
            board[r][c] = "*"

    if show_ships:
        for (r, c) in ship_cells:
            if board[r][c] == ".":
                board[r][c] = "O"

    print("  " + " ".join(letters))
    for i, row in enumerate(board):
        print(f"{i+1:2} " + " ".join(row))




def all_ships_sunk(ships):
    return all(len(ship) == 0 for ship in ships)