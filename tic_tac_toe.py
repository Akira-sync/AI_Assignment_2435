#Check winner
def check_winner(board):
    win_pos = [(0,1,2), (3,4,5), (6,7,8),
               (0,3,6), (1,4,7), (2,5,8),
               (0,4,8), (2,4,6)]

    for a,b,c in win_pos:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None

#Minimax algorithm
def minimax(board, is_maximizing):
    winner = check_winner(board)

    if winner == "O":
        return 1

    if winner == "X":
        return -1

    if " " not in board:
        return 0

    if is_maximizing:
        best_score = -float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"

                score = minimax(board, False)

                board[i] = " "

                best_score = max(score, best_score)

        return best_score
    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"

                score = minimax(board, True)

                board[i] = " "

                best_score = min(score, best_score)

        return best_score

#Find best move for AI
def best_move(board):
    best_score = -float("inf")
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"

            score = minimax(board, False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move

#Display board
def print_board(board):

    print()

    for i in range(0, 9, 3):

        print(board[i], "|", board[i+1], "|", board[i+2])

        if i < 6:
            print("---------")

    print()


# Main game
def play_game():

    board = [" " for _ in range(9)]

    while True:

        print_board(board)

        # Human turn
        move = int(input("Enter position (0-8): "))

        if move < 0 or move > 8 or board[move] != " ":
            print("Invalid move!")
            continue

        board[move] = "X"

        if check_winner(board) == "X":
            print_board(board)
            print("You win!")
            break

        if " " not in board:
            print_board(board)
            print("Draw!")
            break

        # AI turn
        ai_move = best_move(board)

        board[ai_move] = "O"

        if check_winner(board) == "O":
            print_board(board)
            print("AI wins!")
            break

        if " " not in board:
            print_board(board)
            print("Draw!")
            break


play_game()

