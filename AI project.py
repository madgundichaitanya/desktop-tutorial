
import tkinter as tk
from tkinter import messagebox
import random

# Create the main application window
root = tk.Tk()
root.title("AI Tic-Tac-Toe Game")
root.geometry("500x750")
root.resizable(False, False)


# Game variables
board = [""] * 9
buttons = []

human_score = 0
ai_score = 0
draw_score = 0

game_over = False
difficulty = tk.StringVar()
ai_after_id = None


# Check whether a player has won
def check_winner(current_board):

    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:

        if (current_board[a] != "" and
                current_board[a] == current_board[b] ==
                current_board[c]):

            return current_board[a]

    return None


#----------------------------------

def get_winning_positions(current_board):

    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:

        if (current_board[a] != "" and
                current_board[a] == current_board[b] ==
                current_board[c]):

            return [a, b, c]

    return []


# Minimax algorithm

def minimax(current_board, is_ai, depth=0):

    winner = check_winner(current_board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if "" not in current_board:
        return 0

    if is_ai:

        best_score = -float("inf")

        for i in range(9):

            if current_board[i] == "":

                current_board[i] = "O"

                score = minimax(
                    current_board,
                    False,
                    depth + 1
                )

                current_board[i] = ""

                best_score = max(best_score, score)

        return best_score

    else:

        best_score = float("inf")

        for i in range(9):

            if current_board[i] == "":

                current_board[i] = "X"

                score = minimax(
                    current_board,
                    True,
                    depth + 1
                )

                current_board[i] = ""

                best_score = min(best_score, score)

        return best_score


# Find the best move for AI
def find_best_move():

    best_score = -float("inf")
    best_move = None

    for i in range(9):

        if board[i] == "":

            board[i] = "O"

            score = minimax(board, False)

            board[i] = ""

            if score > best_score:

                best_score = score
                best_move = i

    return best_move

#-----------------
def find_medium_move():

    # Step 1: Check if AI can win immediately
    for i in range(9):

        if board[i] == "":

            board[i] = "O"

            if check_winner(board) == "O":
                board[i] = ""
                return i

            board[i] = ""

    # Step 2: Check if human can win immediately
    for i in range(9):

        if board[i] == "":

            board[i] = "X"

            if check_winner(board) == "X":
                board[i] = ""
                return i

            board[i] = ""

    # Step 3: Otherwise select a random empty position
    available_moves = [
        i for i in range(9) if board[i] == ""
    ]

    if available_moves:
        return random.choice(available_moves)

    return None
#----------------------------------

def choose_ai_move():

    if difficulty.get() == "Easy":

        available_moves = [
            i for i in range(9) if board[i] == ""
        ]

        if available_moves:
            return random.choice(available_moves)

        return None

    elif difficulty.get() == "Medium":

        return find_medium_move()

    else:

        return find_best_move()




# Update scoreboard
def update_scoreboard():

    score_label.config(
        text=f"Human: {human_score}   "
             f"AI: {ai_score}   Draws: {draw_score}"
    )


# Finish the game
def finish_game(winner):

    global human_score, ai_score, draw_score, game_over

    game_over = True

    # Highlight winning positions
    if winner is not None:

        winning_positions = get_winning_positions(board)

        for position in winning_positions:
            buttons[position].config(
                relief="sunken",
                bd=5
            )

    if winner == "X":

        human_score += 1
        message = "Congratulations! You won!"

    elif winner == "O":

        ai_score += 1
        message = "AI wins! Better luck next time."

    else:

        draw_score += 1
        message = "The game is a draw!"

    update_scoreboard()

    status_label.config(text=message)


# Handle human move
def human_move(position):

    global game_over

    if game_over or board[position] != "":
        return

    board[position] = "X"

    buttons[position].config(
        text="X",
        state="disabled",
        disabledforeground="green"
    )

    winner = check_winner(board)

    if winner:

        finish_game(winner)
        return

    if "" not in board:

        finish_game(None)
        return

    status_label.config(
        text=f"Computer is thinking... ({difficulty.get()} Mode)"
    )

    global ai_after_id

    ai_after_id = root.after(300, ai_move)


# Handle AI move
def ai_move():
    global ai_after_id

    ai_after_id = None

    if game_over:
        return

    position = choose_ai_move()

    if position is not None:

        board[position] = "O"

        buttons[position].config(
            text="O",
            state="disabled",
            disabledforeground="blue"
        )

    winner = check_winner(board)

    if winner:

        finish_game(winner)

    elif "" not in board:

        finish_game(None)

    else:

        status_label.config(
            text="Your turn! Choose your next move."
        )


# Restart the game

def restart_game():

    global board, game_over, ai_after_id

    # Cancel pending AI move
    if ai_after_id is not None:

        root.after_cancel(ai_after_id)
        ai_after_id = None

    # Reset board
    board = [""] * 9

    # Allow a new game
    game_over = False

    # Enable all buttons

    for button in buttons:
        button.config(
            text="",
            state="normal",
            relief="raised",
            bd=2
        )

    # Update game status
    status_label.config(
        text="Your turn! Select a box."
    )

#------------------------------
def reset_scores():

    global human_score, ai_score, draw_score

    human_score = 0
    ai_score = 0
    draw_score = 0

    update_scoreboard()

    status_label.config(
        text="Scores have been reset!"
    )


# Application heading
heading = tk.Label(
    root,
    text="AI TIC-TAC-TOE",
    font=("Arial", 20, "bold")
)

heading.pack(pady=15)
player_label = tk.Label(
    root,
    text="YOU (X)  VS  COMPUTER (O)",
    font=("Arial", 12, "bold"),
    fg="blue"
)

player_label.pack(pady=5)


# Scoreboard
score_label = tk.Label(
    root,
    text="Human: 0   AI: 0   Draws: 0",
    font=("Arial", 12)
)

score_label.pack(pady=10)


# Difficulty selection
difficulty.set("Hard")

difficulty_label = tk.Label(
    root,
    text="Select AI Difficulty:",
    font=("Arial", 12, "bold")
)

difficulty_label.pack(pady=5)

difficulty_menu = tk.OptionMenu(
    root,
    difficulty,
    "Easy",
    "Medium",
    "Hard"
)

difficulty_menu.config(
    font=("Arial", 11),
    width=12
)

difficulty_menu.pack(pady=5)



# Game board
board_frame = tk.Frame(root)
board_frame.pack(pady=15)

for i in range(9):

    button = tk.Button(
        board_frame,
        text="",
        font=("Arial", 24, "bold"),
        width=5,
        height=2,
        command=lambda pos=i: human_move(pos)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=4,
        pady=4
    )

    buttons.append(button)


# Game status
status_label = tk.Label(
    root,
    text="Your turn! Select a box.",
    font=("Arial", 12)
)

status_label.pack(pady=10)


# Restart button
restart_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12),
    command=restart_game
)

restart_button.pack(pady=10)


# Start application
root.mainloop()
