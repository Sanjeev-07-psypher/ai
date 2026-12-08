
def display(board):
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("---------")
    print()


def winner(board):

    win = [[0,1,2], [3,4,5], [6,7,8],
           [0,3,6], [1,4,7], [2,5,8],
           [0,4,8], [2,4,6]]

    for x in win:
        a, b, c = x

        if board[a] == board[b] == board[c] and board[a] != "-":
            return board[a]

    return None


# minimax with alpha beta pruning
def minimax(board, computer, alpha, beta):

    result = winner(board)

    if result == "O":
        return 1

    if result == "X":
        return -1

    if "-" not in board:
        return 0

    if computer:

        best = -100

        for i in range(9):

            if board[i] == "-":

                board[i] = "O"
                score = minimax(board, False, alpha, beta)
                board[i] = "-"

                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:

        best = 100

        for i in range(9):

            if board[i] == "-":

                board[i] = "X"
                score = minimax(board, True, alpha, beta)
                board[i] = "-"

                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


# computer chooses its move
def computer_move(board):

    best = -100
    move = -1

    for i in range(9):

        if board[i] == "-":

            board[i] = "O"

            score = minimax(board, False, -100, 100)

            board[i] = "-"

            if score > best:
                best = score
                move = i

    board[move] = "O"


# main game
board = ["-"] * 9

print("Positions are numbered from 1 to 9")

while True:

    display(board)

    pos = int(input("Enter your position (1-9): "))

    if pos < 1 or pos > 9 or board[pos-1] != "-":
        print("Invalid position! Try again")
        continue

    board[pos-1] = "X"

    if winner(board) == "X":
        display(board)
        print("Human Wins!")
        break

    if "-" not in board:
        display(board)
        print("Match Draw!")
        break

    computer_move(board)

    print("Computer played!")

    if winner(board) == "O":
        display(board)
        print("Computer Wins! You Lose!")
        break

    if "-" not in board:
        display(board)
        print("Match Draw!")
        break
