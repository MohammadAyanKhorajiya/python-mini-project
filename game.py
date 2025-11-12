board = [' ' for _ in range(9)]

def display_board():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("-" * 9)
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("-" * 9)
    print(f"{board[6]} | {board[7]} | {board[8]}")

def player_move(player):
    while True:
        try:
            move = int(input(f"Player {player}, position chuno (1-9): ")) - 1
            if move < 0 or move > 8:
                print("Galat position! 1 thi 9 sudhi chuno.")
            elif board[move] != ' ':
                print("Aa position pelathi bhareli che! Biji chuno.")
            else:
                board[move] = player
                break
        except ValueError:
            print("Galat input! Number dakhlo (1-9).")

def check_win(player):
    if (board[0] == player and board[1] == player and board[2] == player) or \
       (board[3] == player and board[4] == player and board[5] == player) or \
       (board[6] == player and board[7] == player and board[8] == player):
        return True
    if (board[0] == player and board[3] == player and board[6] == player) or \
       (board[1] == player and board[4] == player and board[7] == player) or \
       (board[2] == player and board[5] == player and board[8] == player):
        return True
    if (board[0] == player and board[4] == player and board[8] == player) or \
       (board[2] == player and board[4] == player and board[6] == player):
        return True
    return False

def check_draw():
    return ' ' not in board

def play_game():
    print("Welcome to Tic Tac Toe!")
    print("Positions are numbered 1 to 9:")
    print("1 | 2 | 3")
    print("---------")
    print("4 | 5 | 6")
    print("---------")
    print("7 | 8 | 9")
    
    current_player = 'X'
    while True:
        display_board()
        player_move(current_player)
        if check_win(current_player):
            display_board()
            print(f"Player {current_player} jeetyu! Badhai!")
            break
        if check_draw():
            display_board()
            print("Game draw! Koi jeetyu nahi.")
            break
        current_player = 'O' if current_player == 'X' else 'X'

play_game()