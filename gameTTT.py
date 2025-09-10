# gameTTT.py

def display(board):
    print(" | ".join(board[0]))
    print("-----------")
    print(" | ".join(board[1]))
    print("-----------")
    print(" | ".join(board[2]))


def new_board():
    return [["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"]]


def choose_markers():
    while True:
        choice = input("Player 1, would you like to be X or O? ").strip().upper()
        if choice in ('X', 'O'):
            return (choice, 'O' if choice == 'X' else 'X')
        else:
            print("Invalid choice, please pick X or O.")


def player_choice(board):
    while True:
        try:
            choice = int(input("Choose a position (1-9): "))
        except ValueError:
            print("Sorry, that isn't an option, please try again.")
            continue

        if choice not in range(1, 10):
            print("Out of range, please choose 1–9.")
            continue

        index = choice - 1
        row = index // 3
        col = index % 3

        if board[row][col] in ['X', 'O']:
            print("That spot is already taken, choose another.")
            continue

        return row, col


def check_winner(board, mark):
    # All possible win combinations
    win_conditions = [
        board[0], board[1], board[2],  # rows
        [board[0][0], board[1][0], board[2][0]],  # columns
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],  # diagonals
        [board[0][2], board[1][1], board[2][0]]
    ]
    return any(line == [mark] * 3 for line in win_conditions)