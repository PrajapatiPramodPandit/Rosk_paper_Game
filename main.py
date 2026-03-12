import tkinter as tk
import random

# Choices
choices = ["Rock", "Paper", "Scissors"]

# Scores
user_score = 0
computer_score = 0

# Function to play game
def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    result_text = f"You chose: {user_choice}\nComputer chose: {computer_choice}\n"

    if user_choice == computer_choice:
        result_text += "Result: It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result_text += "Result: You Win!"
        user_score += 1
    else:
        result_text += "Result: Computer Wins!"
        computer_score += 1

    result_label.config(text=result_text)
    score_label.config(text=f"Your Score: {user_score}   Computer Score: {computer_score}")

# Main Window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("500x400")
root.config(bg="#a3f4ff")

# Title
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"), fg="red",bg="#a3f4ff")
title.pack(pady=10)

# Instruction
instruction = tk.Label(root, text="Choose Rock, Paper, or Scissors", font=("Arial", 12), bg="#a3f4ff")
instruction.pack(pady=5)

# Buttons Frame
frame = tk.Frame(root, bg="#a3f4ff")
frame.pack(pady=10)

rock_btn = tk.Button(frame, text="Rock", width=10, command=lambda: play("Rock"),bg="#c3a2ff")
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(frame, text="Paper", width=10, command=lambda: play("Paper"),bg="#c3a2ff")
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(frame, text="Scissors", width=10, command=lambda: play("Scissors"),bg="#c3a2ff")
scissors_btn.grid(row=0, column=2, padx=5)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12),fg="blue", bg="#a3f4ff")
result_label.pack(pady=20)

# Score Label
score_label = tk.Label(root, text="Your Score: 0   Computer Score: 0",bg="#ffdf42", font=("Arial", 12, "bold"))
score_label.pack()

# Run App
root.mainloop()