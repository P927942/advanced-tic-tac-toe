from game import TicTacToe

game = TicTacToe()

game.board = [
    ['X', 'X', 'X'],
    [' ', 'O', ' '],
    [' ', ' ', 'O']
]

game.print_board()

if game.check_winner('X'):
    print("X wins")
else:
    print("No winner")

