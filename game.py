class TicTacToe:
    def __init__(self):
        
        self.board = [
            [' ', ' ', ' '],
            [' ', ' ', ' '],
            [' ', ' ', ' ']
        ]
        self.current_player = 'X'
        self.move_history = []
        self.score = {'X': 0, 'O': 0}
        
