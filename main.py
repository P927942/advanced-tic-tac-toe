from game import TicTacToe

def position_to_coords(position):
    row = (position - 1) // 3
    col = (position - 1) % 3
    return row, col

game = TicTacToe()

while True:
    game.print_board()
    move = input("Enter position (1-9): ")

    if not move.isdigit():
        print("Invalid input. Enter a number.")
        continue

    position = int(move)

    if position < 1 or position > 9:
        print("Position must be between 1 and 9.")
        continue

    row, col = position_to_coords(position)

    if not game.make_move(row, col):
        print("Cell already occupied.")
        continue

    if game.check_winner(game.current_player):
        game.print_board()
        print(f"Player {game.current_player} wins!")
        break

    game.switch_player()

