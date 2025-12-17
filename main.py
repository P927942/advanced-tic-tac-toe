from game import TicTacToe

game = TicTacToe()

# First move
game.make_move(0, 0)   # X
game.switch_player()

# Second move
game.make_move(1, 1)   # O
game.switch_player()

# Invalid move (same cell)
success = game.make_move(0, 0)

game.print_board()

print("Invalid move accepted?", success)
print("Current player:", game.current_player)
