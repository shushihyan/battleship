def is_straight_line(cells):
    first_row, first_col = next(iter(cells))

    same_row = all(cell[0] == first_row for cell in cells)
    same_col = all(cell[1] == first_col for cell in cells)

    return same_row or same_col


def are_cells_consecutive(cells):
  
    if not is_straight_line(cells):
        return False

    rows = [cell[0] for cell in cells]
    cols = [cell[1] for cell in cells]

    rows = sorted(rows)
    cols = sorted(cols)


    if all(row == rows[0] for row in rows):
        for i in range(len(cols) - 1):
            if cols[i + 1] - cols[i] != 1:
                return False
        return True

 
    if all(col == cols[0] for col in cols):
        for i in range(len(rows) - 1):
            if rows[i + 1] - rows[i] != 1:
                return False
        return True

    return False


def parse_coordinate(coord):
    col = ord(coord[0]) - ord('A')  
    row  = int(coord[1:]) - 1
    return (row, col)


def is_valid_coordinate(coord):
    if len(coord) <= 3:
        if 'A' <= coord[0] <= 'J':
            if coord[1:].isdigit() and 1 <= int(coord[1:]) <= 10:
                return True
    return False


def format_coordinate(row, col):
    col = chr(ord('A') + col) 
    row = row + 1
    return(col + str(row))

def get_neighbors(row, col):
    neighbors = []

    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            neighbors.append((row + dr, col + dc))
    return neighbors

def is_touching(existing_ships, new_ship_cells):
    for cell in new_ship_cells:
        row, col = cell
        neighbors = get_neighbors(row, col)
        for ship in existing_ships:
            for neighbor in neighbors:
                if neighbor in ship:
                    return True
    return False


def is_valid_ship(new_ship_cells, existing_ships):
    line = is_straight_line(new_ship_cells)
    if not line:
        return False
    podryad = are_cells_consecutive(new_ship_cells)
    if not podryad:
        return False
    touch = is_touching(existing_ships, new_ship_cells)
    if touch:
        return False
    return True