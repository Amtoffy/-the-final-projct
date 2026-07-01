import tkinter as tk
import random
root = tk.Tk()
root.title("Rock, Paper, Scissors Pro")
root.geometry("450x550")
root.configure(bg="#1e1e2e") 
scores = {"Wins": 0, "Losses": 0, "Ties": 0}

def play(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    emojis = {"Rock": "✊", "Paper": "✋", "Scissors": "✌️"}
    if user_choice == computer_choice:
        result = "IT'S A TIE! "
        color = "#ffb86c"  
        scores["Ties"] += 1
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "YOU WIN! 🎉"
        color = "#50fa7b"  
        scores["Wins"] += 1
    else:
        result = "COMPUTER WINS! 💻"
        color = "#ff5555"  
        scores["Losses"] +=1
    user_disp.config(text=f"{emojis[user_choice]}\nYou")
    comp_disp.config(text=f"{emojis[computer_choice]}\nComputer")
    
    result_label.config(text=result, fg=color)
    score_label.config(text=f"Wins: {scores['Wins']}  |  Losses: {scores['Losses']}  |  Ties: {scores['Ties']}")
def on_enter(e, hover_color):
    e.widget.config(bg=hover_color)

def on_leave(e, normal_color):
    e.widget.config(bg=normal_color)

title_label = tk.Label(root, text="ROCK PAPER SCISSORS", font=("Segoe UI", 18, "bold"), bg="#1e1e2e", fg="#f8f8f2")
title_label.pack(pady=(25, 10))


score_label = tk.Label(root, text="Wins: 0  |  Losses: 0  |  Ties: 0", font=("Segoe UI", 11), bg="#282a36", fg="#bd93f9", width=35, height=2, bd=0)
score_label.pack(pady=10)


display_frame = tk.Frame(root, bg="#1e1e2e")
display_frame.pack(pady=20)

card_style = {"font": ("Segoe UI", 14), "bg": "#282a36", "fg": "#f8f8f2", "width": 10, "height": 3, "relief": "flat"}
user_disp = tk.Label(display_frame, text="-\nYou", **card_style)
user_disp.grid(row=0, column=0, padx=20)

vs_label = tk.Label(display_frame, text="VS", font=("Segoe UI", 16, "bold"), bg="#1e1e2e", fg="#6272a4")
vs_label.grid(row=0, column=1)

comp_disp = tk.Label(display_frame, text="-\nComputer", **card_style)
comp_disp.grid(row=0, column=2, padx=20)


result_label = tk.Label(root, text="Make your move to start", font=("Segoe UI", 14, "bold"), bg="#1e1e2e", fg="#6272a4")
result_label.pack(pady=15)


btn_frame = tk.Frame(root, bg="#1e1e2e")
btn_frame.pack(pady=20)

btn_base_style = {"font": ("Segoe UI", 12, "bold"), "width": 10, "height": 2, "bd": 0, "fg": "#1e1e2e", "cursor": "hand2", "activebackground": "#f8f8f2"}


rock_btn = tk.Button(btn_frame, text="✊ Rock", bg="#ff79c6", command=lambda: play("Rock"), **btn_base_style)
rock_btn.grid(row=0, column=0, padx=8)
rock_btn.bind("<Enter>", lambda e: on_enter(e, "#ff92df"))
rock_btn.bind("<Leave>", lambda e: on_leave(e, "#ff79c6"))


paper_btn = tk.Button(btn_frame, text="✋ Paper", bg="#8be9fd", command=lambda: play("Paper"), **btn_base_style)
paper_btn.grid(row=0, column=1, padx=8)
paper_btn.bind("<Enter>", lambda e: on_enter(e, "#a4f0ff"))
paper_btn.bind("<Leave>", lambda e: on_leave(e, "#8be9fd"))

scissors_btn = tk.Button(btn_frame, text="✌️ Scissors", bg="#bd93f9", command=lambda: play("Scissors"), **btn_base_style)
scissors_btn.grid(row=0, column=2, padx=8)
scissors_btn.bind("<Enter>", lambda e: on_enter(e, "#d1b5ff"))
scissors_btn.bind("<Leave>", lambda e: on_leave(e, "#bd93f9")) 

root.mainloop()