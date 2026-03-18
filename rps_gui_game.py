import tkinter as tk
import random
import sys

try:
    import winsound
    def play_win_sound():
        winsound.Beep(1000, 300)

    def play_lose_sound():
        winsound.Beep(400, 300)

    def play_tie_sound():
        winsound.Beep(700, 300)

except:
    def play_win_sound(): pass
    def play_lose_sound(): pass
    def play_tie_sound(): pass


root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("500x600")
root.config(bg="#1e1e2f")

user_score = 0
computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

def animate_result(text, color):
    result_label.config(text=text, fg=color)
    for i in range(6):
        root.after(i * 200, lambda c=color: result_label.config(fg="white"))
        root.after(i * 200 + 100, lambda c=color: result_label.config(fg=c))


def play(user_choice):
    global user_score, computer_score
    
    computer_choice = random.choice(choices)
    
    user_choice_label.config(text=f"You: {user_choice}")
    computer_choice_label.config(text=f"Computer: {computer_choice}")
    
    if user_choice == computer_choice:
        animate_result("It's a Tie! 🤝", "yellow")
        play_tie_sound()
        
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Scissors" and computer_choice == "Paper") or \
         (user_choice == "Paper" and computer_choice == "Rock"):
        user_score += 1
        animate_result("You Win! 🎉", "green")
        play_win_sound()
        
    else:
        computer_score += 1
        animate_result("You Lose! 😢", "red")
        play_lose_sound()
    
    score_label.config(text=f"Score  You: {user_score}  |  Computer: {computer_score}")


def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    score_label.config(text="Score  You: 0  |  Computer: 0")
    user_choice_label.config(text="You: ")
    computer_choice_label.config(text="Computer: ")
    result_label.config(text="")


title = tk.Label(root, text="🎮 ROCK PAPER SCISSORS 🎮",
                 font=("Arial", 18, "bold"),
                 bg="#1e1e2f", fg="#00f5ff")
title.pack(pady=20)

score_label = tk.Label(root, text="Score  You: 0  |  Computer: 0",
                       font=("Arial", 14),
                       bg="#1e1e2f", fg="white")
score_label.pack(pady=10)

user_choice_label = tk.Label(root, text="You: ",
                             font=("Arial", 14),
                             bg="#1e1e2f", fg="#ffcc00")
user_choice_label.pack(pady=5)

computer_choice_label = tk.Label(root, text="Computer: ",
                                 font=("Arial", 14),
                                 bg="#1e1e2f", fg="#ff6699")
computer_choice_label.pack(pady=5)

result_label = tk.Label(root, text="",
                        font=("Arial", 20, "bold"),
                        bg="#1e1e2f")
result_label.pack(pady=20)

button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=20)

rock_btn = tk.Button(button_frame, text="🪨 Rock",
                     font=("Arial", 12, "bold"),
                     bg="#ff5733", fg="white",
                     width=10,
                     command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(button_frame, text="📄 Paper",
                      font=("Arial", 12, "bold"),
                      bg="#33c1ff", fg="white",
                      width=10,
                      command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(button_frame, text="✂️ Scissors",
                         font=("Arial", 12, "bold"),
                         bg="#9d33ff", fg="white",
                         width=10,
                         command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

reset_btn = tk.Button(root, text="🔄 Reset Game",
                      font=("Arial", 12, "bold"),
                      bg="#00cc66", fg="white",
                      width=15,
                      command=reset_game)
reset_btn.pack(pady=20)

root.mainloop()