
import tkinter as tk
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("400x500")
        
        # Game State
        self.board = [""] * 9  # 3x3 grid represented as a flat list
        self.current_player = "X"
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        
        # UI Elements
        self.buttons = []
        self.create_widgets()
    
    def create_widgets(self):
        """Create the game UI."""
        self.score_label = tk.Label(self.root, text="X: 0 | O: 0", font=("Arial", 14))
        self.score_label.pack(pady=10)
        
        self.result_label = tk.Label(self.root, text="", font=("Arial", 16))
        self.result_label.pack(pady=10)

        # Create game board (buttons)
        frame = tk.Frame(self.root)
        frame.pack()

        for i in range(3):
            for j in range(3):
                button = tk.Button(frame, text="", font=("Arial", 20), width=5, height=2,
                                   command=lambda idx=i*3+j: self.handle_click(idx))
                button.grid(row=i, column=j)
                self.buttons.append(button)
        
        # Restart Button
        restart_button = tk.Button(self.root, text="Restart", font=("Arial", 14), command=self.restart_game)
        restart_button.pack(pady=20)
        
        self.update_score_label()
  
     

    def handle_click(self, index):
        """Handle button click event."""
        if self.board[index] == "" and self.current_player == "X":
            self.board[index] = "X"
            self.buttons[index].config(text="X")
            if not self.check_winner():
                self.switch_player()
                self.computer_move()

    def computer_move(self):
        """Simulate computer's move."""
        available_buttons = [i for i in range(9) if self.board[i] == ""]
        if available_buttons:
            move = random.choice(available_buttons)
            self.board[move] = "O"
            self.buttons[move].config(text="O")
            if not self.check_winner():
                self.switch_player()

    def switch_player(self):
        """Switch between players."""
        self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        """Check if there is a winner or a tie."""
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        
        for combination in winning_combinations:
            if self.board[combination[0]] == self.board[combination[1]] == self.board[combination[2]] and self.board[combination[0]] != "":
                self.highlight_winner(combination)
                self.update_score()
                self.show_result(f"{self.board[combination[0]]} Wins!")
                return True
        
        if "" not in self.board:  # Check for a tie
            self.highlight_tie()
            self.show_result("Tie! No Winner!")
            self.update_score()
            return True
        
        return False

    def highlight_winner(self, combination):
        """Highlight the winning combination."""
        for idx in combination:
            self.buttons[idx].config(bg="cyan")
    
    def highlight_tie(self):
        """Highlight the tie situation."""
        for button in self.buttons:
            button.config(bg="red")
    
    def show_result(self, message):
        """Display the result of the game."""
        self.result_label.config(text=message, fg="cyan" if "Wins" in message else "red")
    
    def update_score(self):
        """Update the score and reset the game board."""
        if "X Wins" in self.result_label["text"]:
            self.player_score += 1
        elif "O Wins" in self.result_label["text"]:
            self.computer_score += 1
        else:
            self.ties += 1
        
        self.update_score_label()
        self.disable_buttons()

    def update_score_label(self):
        """Update the score label."""
        self.score_label.config(text=f"X: {self.player_score} | O: {self.computer_score}")

    def disable_buttons(self):
        """Disable all the buttons after a game ends."""
        for button in self.buttons:
            button.config(state="disabled")

    def restart_game(self):
        """Restart the game."""
        self.board = [""] * 9
        self.current_player = "X"
        for button in self.buttons:
            button.config(text="", bg="SystemButtonFace", state="normal")
        self.result_label.config(text="")
        self.update_score_label()

# Main program
if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()