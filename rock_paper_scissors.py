import tkinter as tk
import random

# Scores
player_score = 0
computer_score = 0

def play(player_choice):
    global player_score, computer_score

    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)

    # Show choices
    result_label.config(text=f"You: {player_choice}   |   Computer: {computer_choice}")

    # Decide winner
    if player_choice == computer_choice:
        result = "It's a tie!"
        final_label.config(text=result, fg="gray")
    elif (player_choice == "Rock" and computer_choice == "Scissors") or \
         (player_choice == "Paper" and computer_choice == "Rock") or \
         (player_choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
        final_label.config(text=result, fg="green")
        player_score += 1
    else:
        result = "You lose!"
        final_label.config(text=result, fg="red")
        computer_score += 1

    # Update score
    score_label.config(text=f"You: {player_score}    Computer: {computer_score}")

def reset_score():
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    score_label.config(text="You: 0    Computer: 0")
    result_label.config(text="")
    final_label.config(text="Score reset!", fg="blue")

# Window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("450x400")
root.resizable(False, False)

# Title
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 22, "bold"))
title.pack(pady=10)

# Score
score_label = tk.Label(root, text="You: 0    Computer: 0", font=("Arial", 16))
score_label.pack(pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=15)

rock_btn = tk.Button(button_frame, text="✊ Rock", font=("Arial", 14), width=12,
                     command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=8)

paper_btn = tk.Button(button_frame, text="✋ Paper", font=("Arial", 14), width=12,
                      command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=8)

scissors_btn = tk.Button(button_frame, text="✌️ Scissors", font=("Arial", 14), width=12,
                         command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=8)

# Results
result_label = tk.Label(root, text="", font=("Arial", 13))
result_label.pack(pady=10)

final_label = tk.Label(root, text="", font=("Arial", 18, "bold"))
final_label.pack(pady=5)

# Reset button
reset_btn = tk.Button(root, text="Reset Score", font=("Arial", 12),
                      command=reset_score)
reset_btn.pack(pady=15)

root.mainloop()