from operator import index

print("😊WELCOME TO TIC TAC TOE 😊")
board = []
winning_positions = [[0, 1, 2]
    , [3, 4, 5], [6, 7, 8], [0, 4, 8], [2, 4, 6],[1,4,7],[0,3,6],[2,5,8]]

counter = 0
def create_board():
    if len(board) == 0:
        for i in range(9):
            board.append('')
    print(f"""
    {board[0]} | {board[1]} | {board[2]}
_______________
    {board[3]} | {board[4]} | {board[5]} 
_______________ 
    {board[6]} | {board[7]} | {board[8]}   
""")

def mark_x(num):
    board[int(num) - 1] = "X"
def mark_o(num):
    board[int(num) - 1] = "O"

def validate_input(player_input):
    try:
        int(player_input)
    except ValueError:
        create_board()
        print("Please input a number.")
        return False
    return True

def already_occupied(player_input):
    if board[int(player_input) - 1] == "O" or board[int(player_input) - 1] == "X":
        create_board()
        print("Sorry, This position has already been taken.\nTry choosing another position.")
        return True
    return False

def check_winner(player):
    x_current_pos = []
    y_current_pos = []
    for i in range(9):
        if board[i] == "O":
            y_current_pos.append(i)
        if board[i] == "X":
            x_current_pos.append(i)

    if len(x_current_pos) > 2 or len(y_current_pos) > 2:
        print("This is true")
        for position in winning_positions:
            if position[1] in x_current_pos and position[2] in x_current_pos:
                if position[0] in x_current_pos:
                    x_current_pos = position
            if  position[1] in y_current_pos and position[2] in y_current_pos:
                if position[0] in y_current_pos:
                    y_current_pos = position

    print(x_current_pos)
    print(y_current_pos)
    if x_current_pos in winning_positions and y_current_pos in winning_positions:
        return "draw"
    else:
        if x_current_pos in winning_positions:
            return True
        elif y_current_pos in winning_positions:
            return True
        return False
    pass


create_board()
while True:
    player1 = input("Player One: Mark X on any position (1-9): ")
    if validate_input(player1):
        if not already_occupied(player1):
            mark_x(player1)
            if check_winner("X") == "draw" :
                create_board()
                print("That's a draw😔")
                break
            elif check_winner("X"):
                create_board()
                print("Player one is the winner🎉🥳")
                break
            create_board()
            player2 = input("Player Two: Mark O on any position (1 - 9): ")
            while not validate_input(player2):
                player2 = input("Player Two: Mark O on any position (1 - 9): ")
            if not already_occupied(player2):
                mark_o(player2)
                if check_winner("O") and check_winner("O") != "draw":
                    print("Player two is the winner🎉🥳")
                    break
                elif check_winner("O") == "draw":
                    print("That's a draw😔")
                    break
                print(board)
                create_board()
            else:
                while already_occupied(player2):
                    player2 = input("Player Two: Mark O on any position (1 - 9): ")
                mark_o(player2)
                if check_winner("O") and check_winner("O") != "draw":
                    print("Player two is the winner🎉🥳")
                    break
                elif check_winner("O") == "draw":
                    print("That's a draw😔")
                    break
                mark_o(player2)
                create_board()
        else:
            create_board()
            continue
    else:
        create_board()
        continue