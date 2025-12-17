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
    
    def undo(self):
        if self.move_history==[]:
            return False
        
        row,col,player=self.move_history.pop()
        

        self.board[row][col]=' '
        self.current_player=player
        return True

        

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
    
    def make_move(self, row, col):
        # Check if cell is already occupied
        if self.board[row][col] != ' ':
            return False

        # Place the move
        self.board[row][col] = self.current_player

        # Save move for undo
        self.move_history.append((row, col, self.current_player))

        return True
    
    def switch_player(self):
        if self.current_player == 'X':
            self.current_player = 'O'
        else:
            self.current_player = 'X'

    def is_draw(self):
        return all(cell != ' ' for row in self.board for cell in row) 
    
    def reset_board(self):
        self.board = [
            [' ', ' ', ' '],
            [' ', ' ', ' '],
            [' ', ' ', ' ']
        ]
        self.current_player = 'X'
        self.move_history.clear()

    def update_score(self, winner):
        self.score[winner] += 1

    

    

    




        

        
