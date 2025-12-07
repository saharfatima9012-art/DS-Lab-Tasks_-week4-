import math

# --- Display Board ---
def show_board(board):
    print()
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--|---|--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--|---|--")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print()

# --- Check Winner ---
def check_winner(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],  # rows
        [0,3,6],[1,4,7],[2,5,8],  # cols
        [0,4,8],[2,4,6]           # diagonals
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    return None

# --- Check if board full ---
def is_full(board):
    return ' ' not in board

# --- Minimax algorithm ---
def minimax(board, is_maximizing):
    winner = check_winner(board)
    if winner == 'O':
        return 1
    if winner == 'X':
        return -1
    if is_full(board):
        return 0

    if is_maximizing:  # AI turn
        best_score = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(board, False)
                board[i] = ' '
                best_score = max(score, best_score)
        return best_score
    else:  # Player turn
        best_score = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(board, True)
                board[i] = ' '
                best_score = min(score, best_score)
        return best_score

# --- Find best move for AI ---
def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move

# --- Main game loop ---
def play_game():
    board = [' '] * 9
    print("🎮 Tic Tac Toe (You = X, Computer = O)")
    show_board(['0','1','2','3','4','5','6','7','8'])

    while True:
        show_board(board)
        try:
            player_move = int(input("Enter your move (0–8): "))
        except ValueError:
            print("❌ Please enter a number between 0–8.")
            continue
        if player_move not in range(9) or board[player_move] != ' ':
            print("❌ Invalid move! Try again.")
            continue
        board[player_move] = 'X'

        if check_winner(board) == 'X':
            show_board(board)
            print("🎉 You win!")
            break
        if is_full(board):
            show_board(board)
            print("🤝 It's a draw!")
            break

        print("💻 Computer is thinking...")
        move = best_move(board)
        board[move] = 'O'

        if check_winner(board) == 'O':
            show_board(board)
            print("💻 Computer wins!")
            break
        if is_full(board):
            show_board(board)
            print("🤝 It's a draw!")
            break

if _name_ == "_main_":
    play_game()