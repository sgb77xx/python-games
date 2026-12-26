import tkinter as tk
from tkinter import messagebox

def check_winner():
    # Check rows, columns, diagonals
    for i in range(3):
        if board[i][0]["text"] == board[i][1]["text"] == board[i][2]["text"] != "":
            return board[i][0]["text"]
        if board[0][i]["text"] == board[1][i]["text"] == board[2][i]["text"] != "":
            return board[0][i]["text"]
    if board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"] != "":
        return board[0][0]["text"]
    if board[0][2]["text"] == board[1][1]["text"] == board[2][0]["text"] != "":
        return board[0][2]["text"]
    return None

def check_tie():
    for row in board:
        for btn in row:
            if btn["text"] == "":
                return False
    return True

def button_click(row, col):
    global current_player
    if board[row][col]["text"] == "" and not game_over:
        board[row][col]["text"] = current_player
        winner = check_winner()
        if winner:
            messagebox.showinfo("Game Over", f"{winner} wins!")
            disable_buttons()
            return
        if check_tie():
            messagebox.showinfo("Game Over", "It's a tie!")
            disable_buttons()
            return
        current_player = "O" if current_player == "X" else "X"
        status_label.config(text=f"Player {current_player}'s turn")

def disable_buttons():
    global game_over
    game_over = True
    for row in board:
        for btn in row:
            btn.config(state="disabled")

def reset_game():
    global current_player, game_over
    current_player = "X"
    game_over = False
    status_label.config(text="Player X's turn")
    for row in board:
        for btn in row:
            btn.config(text="", state="normal")

# Window
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("350x420")
root.resizable(False, False)

current_player = "X"
game_over = False
board = [[None for _ in range(3)] for _ in range(3)]

status_label = tk.Label(root, text="Player X's turn", font=("Arial", 16))
status_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

for r in range(3):
    for c in range(3):
        btn = tk.Button(frame, text="", font=("Arial", 24), width=4, height=2,
                        command=lambda row=r, col=c: button_click(row, col))
        btn.grid(row=r, column=c, padx=5, pady=5)
        board[r][c] = btn

reset_btn = tk.Button(root, text="Reset Game", font=("Arial", 12), command=reset_game)
reset_btn.pack(pady=15)

root.mainloop()