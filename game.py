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

    def print_board(self):
        print()
        for row in self.board:
            print("|".join(row))

    def check_winner(self, player):
        # Row check
        for row in self.board:
            if row[0] == row[1] == row[2] == player:
                return True

        # Column check
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] == player:
                return True

        # Diagonal checks
        if self.board[0][0] == self.board[1][1] == self.board[2][2] == player:
            return True

        if self.board[0][2] == self.board[1][1] == self.board[2][0] == player:
            return True

        return False
    
    


        

        
