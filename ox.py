import numpy as np
import random

# Global lists to store player and AI moves (0-8)
O = []
X = []

# --- FIX 1: Winning combinations are now 0-indexed to match board positions ---
win = [[0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
       [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
       [0, 4, 8], [2, 4, 6]]             # Diagonals

def check_win(player_moves):
    """Checks if the given player has won."""
    for w in win:
        # The 'all' function checks if every item in a winning line is in the player's move list
        if all(pos in player_moves for pos in w):
            return True
    return False

def display_board():
    """Displays the current state of the Tic-Tac-Toe board."""
    # Create an empty board
    board = np.array([' '] * 9)
    
    # Place 'O's and 'X's based on the move lists
    # NumPy handles empty lists correctly, so no 'if' check is needed
    board[O] = 'O'
    board[X] = 'X'
    
    # Reshape into a 3x3 grid and print
    print("\n" + str(board.reshape([3, 3])) + "\n")

# --- FIX 2: Replaced the buggy AI with a clear, strategic decision-maker ---
def AI():
    """
    Determines the AI's next move based on a hierarchy of strategies:
    1. Win: If the AI can win, it makes that move.
    2. Block: If the player is about to win, it blocks them.
    3. Strategic Play: Otherwise, it takes the best available strategic spot.
    """
    valid_moves = list(set(range(9)) - set(O + X))

    # 1. Check if AI can win in the next move
    for move in valid_moves:
        if check_win(X + [move]):
            return move

    # 2. Check if the player can win in the next move, and block them
    for move in valid_moves:
        if check_win(O + [move]):
            return move
            
    # 3. If no immediate win or block, play strategically
    # Take the center if available
    if 4 in valid_moves:
        return 4
        
    # Take any available corner
    corners = [0, 2, 6, 8]
    available_corners = [c for c in corners if c in valid_moves]
    if available_corners:
        return random.choice(available_corners)

    # Take any available side
    sides = [1, 3, 5, 7]
    available_sides = [s for s in sides if s in valid_moves]
    if available_sides:
        return random.choice(available_sides)
    
    # This part should not be reached if there are valid moves
    return random.choice(valid_moves)

# --- Main Game Loop ---
print("Welcome to Tic-Tac-Toe! You are 'O'.")
display_board()

while True:
    # --- Player's Turn ---
    try:
        move = int(input("Your move (1-9): ")) - 1
        if move not in range(9) or move in O + X:
            print("Invalid move. Try again.")
            continue
    except ValueError:
        print("Please enter a number between 1 and 9.")
        continue

    O.append(move)
    display_board()

    if check_win(O):
        print("🎉 You win!")
        break
    
    if len(O) + len(X) == 9:
        print("It's a draw!")
        break

    # --- AI's Turn ---
    print("AI is thinking...")
    ai_move = AI()
    X.append(ai_move)
    print(f"AI chose position {ai_move + 1}")
    display_board()

    if check_win(X):
        print("🤖 AI wins!")
        break
        
    if len(O) + len(X) == 9:
        print("It's a draw!")
        break