from gameTTT import display, new_board, choose_markers, player_choice, check_winner

def play_game():
    board = new_board()
    p1, p2 = choose_markers()
    current = p1
    display(board)

    for _ in range(9):
        print(f"\n{current}'s turn.")
        row, col = player_choice(board)
        board[row][col] = current

        if check_winner(board, current):
            display(board)
            print(f"{current} wins!")
            return

        display(board)
        current = p2 if current == p1 else p1

    print("It's a draw!")


def main():
    while True:
        play_game()
        replay = input("Play again? (y/n): ").strip().lower()
        if replay != 'y':
            break

    print("\nThanks for playing!")


if __name__ == "__main__":
    main()