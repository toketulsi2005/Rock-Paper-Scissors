import tkinter as tk
import random

# Main Window
root = tk.Tk()
root.title("Rock-Paper-Scissors Game")
root.geometry("420x480")
root.config(bg="#f2f2f2")

# Game choices
choices = ["Rock", "Paper", "Scissors"]

# Score variables
player_score = 0
computer_score = 0
ties = 0

# Labels
label_title = tk.Label(root, text="Rock-Paper-Scissors", font=("Arial", 18, "bold"), bg="#f2f2f2")
label_title.pack(pady=10)

label_player = tk.Label(root, text="Your Choice: ", font=("Arial", 14), bg="#f2f2f2")
label_player.pack()

label_computer = tk.Label(root, text="Computer's Choice: ", font=("Arial", 14), bg="#f2f2f2")
label_computer.pack()

label_result = tk.Label(root, text="Result: ", font=("Arial", 16, "bold"), fg="blue", bg="#f2f2f2")
label_result.pack(pady=20)

# Scoreboard label
label_score = tk.Label(root, text="Score - You: 0 | Computer: 0 | Ties: 0", font=("Arial", 14), fg="green", bg="#f2f2f2")
label_score.pack(pady=10)


# Function to play
def play(choice):
    global player_score, computer_score, ties

    computer_choice = random.choice(choices)
    label_player.config(text=f"Your Choice: {choice}")
    label_computer.config(text=f"Computer's Choice: {computer_choice}")

    if choice == computer_choice:
        result = "It's a Tie!"
        ties += 1
    elif (choice == "Rock" and computer_choice == "Scissors") or \
         (choice == "Paper" and computer_choice == "Rock") or \
         (choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
        player_score += 1
    else:
        result = "You Lose! 😢"
        computer_score += 1

    label_result.config(text=f"Result: {result}")
    label_score.config(text=f"Score - You: {player_score} | Computer: {computer_score} | Ties: {ties}")


# Buttons Frame
frame = tk.Frame(root, bg="#f2f2f2")
frame.pack(pady=20)

btn_rock = tk.Button(frame, text="Rock", width=12, height=2, command=lambda: play("Rock"))
btn_rock.grid(row=0, column=0, padx=10)

btn_paper = tk.Button(frame, text="Paper", width=12, height=2, command=lambda: play("Paper"))
btn_paper.grid(row=0, column=1, padx=10)

btn_scissors = tk.Button(frame, text="Scissors", width=12, height=2, command=lambda: play("Scissors"))
btn_scissors.grid(row=0, column=2, padx=10)

# Reset Button
def reset_game():
    global player_score, computer_score, ties
    player_score = 0
    computer_score = 0
    ties = 0
    label_player.config(text="Your Choice: ")
    label_computer.config(text="Computer's Choice: ")
    label_result.config(text="Result: ")
    label_score.config(text="Score - You: 0 | Computer: 0 | Ties: 0")

btn_reset = tk.Button(root, text="Reset Game", width=15, height=2, bg="red", fg="white", command=reset_game)
btn_reset.pack(pady=15)

# Run the app
root.mainloop()
