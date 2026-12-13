def is_safe(board, row, col, N):
    #Check Column
    for i in range(row):
        if board[i][col] == 1:
            return False

    #Check upper-left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    #Check upper-right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True

def solve_prob(board, row, N):
    #All queens placed
    if row == N:
        return True

    #Try every column
    for col in range(N):
        if is_safe(board, row, col, N):
            board[row][col] = 1

            if solve_prob(board, row + 1, N):
                return True

            #Backtracking
            board[row][col] = 0

    return False

def print_board(board, N):
    for i in range(N):
        for j in range(N):

            if board[i][j] == 1:
                print("Q", end = " ")
            else: 
                print(".", end = " ")
        print()

#Main program
N=5

board = []

for i in range(N):
    row = []
    for j in range(N):
        row.append(0)

    board.append(row)

if solve_prob(board, 0, N):
    print("Solution found: ")
    print_board(board, N)
else:
    print("No solution exits")



