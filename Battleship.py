import random


def create_board(size):
    board = []
    r = 0
    while r < size:
        row = []
        c = 0
        while c < size:
            row.append("~")
            c = c + 1
        board.append(row)
        r = r + 1
    return board


def print_board(board):
    print("")
    for row in board:
        line = ""
        for cell in row:
            line = line + cell + " "
        print(line)


def place_ships(size, lengths):
    ship_groups = []
    occupied = []

    for length in lengths:
        placed = False

        while placed == False:
            # 0 = horizontal, 1 = vertical
            direction = random.randint(0, 1)

            if direction == 0:
                row = random.randint(0, size - 1)
                col = random.randint(0, size - length)
            else:
                row = random.randint(0, size - length)
                col = random.randint(0, size - 1)

            candidate = []
            i = 0
            while i < length:
                if direction == 0:
                    spot = (row, col + i)
                else:
                    spot = (row + i, col)
                candidate.append(spot)
                i = i + 1

            overlap = False
            for spot in candidate:
                if spot in occupied:
                    overlap = True

            if overlap == False:
                ship_groups.append(candidate)
                for spot in candidate:
                    occupied.append(spot)
                placed = True

    return ship_groups


def is_valid_number(text):
    valid_digits = ["1", "2", "3", "4", "5", "6", "7", "8"]
    if text in valid_digits:
        return True
    return False


def get_nearest_distance(row, col, all_ships, hits_list):
    closest = 99

    for spot in all_ships:
        if spot not in hits_list:
            ship_r = spot[0]
            ship_c = spot[1]

            if row > ship_r:
                row_diff = row - ship_r
            else:
                row_diff = ship_r - row

            if col > ship_c:
                col_diff = col - ship_c
            else:
                col_diff = ship_c - col

            distance = row_diff + col_diff

            if distance < closest:
                closest = distance

    return closest


def reveal_ships(board, ships):
    for spot in ships:
        r = spot[0]
        c = spot[1]
        if board[r][c] == "~":
            board[r][c] = "S"


def check_sunk_ships(ship_groups, hits_list):
    sunk = 0
    for ship in ship_groups:
        all_hit = True
        for spot in ship:
            if spot not in hits_list:
                all_hit = False
        if all_hit == True:
            sunk = sunk + 1
    return sunk


def main():
    size = 8
    board = create_board(size)

    ship_lengths = [4, 3, 2]
    ship_groups = place_ships(size, ship_lengths)

    all_ships = []
    for ship in ship_groups:
        for spot in ship:
            all_ships.append(spot)

    hits_list = []
    turns = 25

    print("1 Battleship  (4 squares)")
    print("1 Cruiser     (3 squares)")
    print("1 Patrol Boat (2 squares)")
    print("Symbols: ~ Water | X Hit | O Miss")

    while turns > 0 and len(hits_list) < len(all_ships):
        print_board(board)
        sunk_count = check_sunk_ships(ship_groups, hits_list)
        print("Turns left:", turns, "| Hits:", len(hits_list), "/", len(all_ships), "| Ships sunk:", sunk_count, "/ 3")

        row_text = input("Enter row (1-8): ")
        col_text = input("Enter col (1-8): ")

        if is_valid_number(row_text) == False or is_valid_number(col_text) == False:
            print("Enter numbers from 1 to 8.")
            continue

        row = int(row_text) - 1
        col = int(col_text) - 1

        if board[row][col] == "X" or board[row][col] == "O":
            print("Already fired.")
            continue

        guess = (row, col)

        if guess in all_ships:
            board[row][col] = "X"
            hits_list.append(guess)
            print("Its a HIT!")

            new_sunk = check_sunk_ships(ship_groups, hits_list)
            if new_sunk > sunk_count:
                print("You sunk a ship!")
        else:
            board[row][col] = "O"
            """dist = get_nearest_distance(row, col, all_ships, hits_list)
            print("Miss. Nearest ship is", dist, "squares away.")"""

        turns = turns - 1

    print("")
    if len(hits_list) == len(all_ships):
        print_board(board)
        print("YAAY! You sank all 3 ships with", turns, "turns left.")
    else:
        reveal_ships(board, all_ships)
        print_board(board)
        print("Game Over, The remaining ships are marked with S.")


main()