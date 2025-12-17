from game import TicTacToe

def pos(position):
    row = (position - 1) // 3
    col = (position - 1) % 3
    return row, col

game = TicTacToe()
exit_game= False

while not exit_game:
    while True:
        game.print_board()
        move = input("Enter position (1-9),'u' to undo and 'exit' to quit ")
        if move.lower()=="exit":
            exit_game=True
            break
    
        if move.lower()=='u':
            if not game.undo():
                print(f"Undo not possible")
                continue
            continue

        if not move.isdigit():
            print("Enter a number.")
            continue

        position = int(move)

        if position < 1 or position > 9:
            print("Position must be between 1 and 9.")
            continue

        row, col = pos(position)

        if not game.make_move(row, col):
            print("Cell already occupied.")
            continue

        if game.check_winner(game.current_player):
            game.print_board()
            print(f"Player {game.current_player} wins!")
            game.update_score(game.current_player)
            break

        if game.is_draw():
            game.print_board()
            print(f"its a draw")
            break


        game.switch_player()
    
    print(f"X_score:{game.score['X']},O_score:{game.score['O']}")
        

    replay = input("Play again? (y/n): ")
    if replay.lower() != 'y':
        print("Thanks for playing!")
        break

    game.reset_board()


