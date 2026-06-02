import tkinter as tk
from tkinter import messagebox
import random

# Main Application Class
class RockPaperScissorsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#2C3E50")

        # Scores
        self.user_score = 0
        self.computer_score = 0

        # Title Label
        self.title_label = tk.Label(
            root, text="Rock Paper Scissors", font=("Arial", 20, "bold"),
            bg="#2C3E50", fg="white"
        )
        self.title_label.pack(pady=20)

        # Scoreboard
        self.score_label = tk.Label(
            root, text=f"Player: {self.user_score}  |  Computer: {self.computer_score}",
            font=("Arial", 14), bg="#2C3E50", fg="white"
        )
        self.score_label.pack(pady=10)

        # Result Label
        self.result_label = tk.Label(
            root, text="Make your move!", font=("Arial", 16, "italic"),
            bg="#2C3E50", fg="#F1C40F"
        )
        self.result_label.pack(pady=20)

        # Buttons Frame
        self.button_frame = tk.Frame(root, bg="#2C3E50")
        self.button_frame.pack(pady=20)

        # Buttons
        self.rock_btn = tk.Button(
            self.button_frame, text="🪨 Rock", font=("Arial", 14),
            width=10, command=lambda: self.play("Rock")
        )
        self.rock_btn.grid(row=0, column=0, padx=10)

        self.paper_btn = tk.Button(
            self.button_frame, text="📄 Paper", font=("Arial", 14),
            width=10, command=lambda: self.play("Paper")
        )
        self.paper_btn.grid(row=0, column=1, padx=10)

        self.scissors_btn = tk.Button(
            self.button_frame, text="✂️ Scissors", font=("Arial", 14),
            width=10, command=lambda: self.play("Scissors")
        )
        self.scissors_btn.grid(row=0, column=2, padx=10)

        # Reset Button
        self.reset_btn = tk.Button(
            root, text="🔄 Reset Game", font=("Arial", 12),
            bg="#E74C3C", fg="white", command=self.reset_game
        )
        self.reset_btn.pack(pady=20)

    def play(self, user_choice):
        options = ["Rock", "Paper", "Scissors"]
        computer_choice = random.choice(options)

        if user_choice == computer_choice:
            result = "It's a Tie!"
        elif (user_choice == "Rock" and computer_choice == "Scissors") or \
             (user_choice == "Paper" and computer_choice == "Rock") or \
             (user_choice == "Scissors" and computer_choice == "Paper"):
            result = f"You Win! {user_choice} beats {computer_choice}"
            self.user_score += 1
        else:
            result = f"You Lose! {computer_choice} beats {user_choice}"
            self.computer_score += 1

        # Update Labels
        self.result_label.config(text=result)
        self.score_label.config(
            text=f"Player: {self.user_score}  |  Computer: {self.computer_score}"
        )

        # End Game Condition
        if self.user_score == 5 or self.computer_score == 5:
            winner = "Player" if self.user_score == 5 else "Computer"
            messagebox.showinfo("Game Over", f"{winner} wins the match!")
            self.reset_game()

    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.score_label.config(text=f"Player: {self.user_score}  |  Computer: {self.computer_score}")
        self.result_label.config(text="Make your move!")

# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissorsApp(root)
    root.mainloop()
