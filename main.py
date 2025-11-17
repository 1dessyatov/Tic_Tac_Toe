import tkinter as tk
from tkinter import messagebox, Canvas


class TicTacToeGame:
    PLAYER_X = 'X'
    PLAYER_O = 'O'
    EMPTY_CELL = 0
    WINNING_COMBINATIONS = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)  # Diagonals
    ]

    def __init__(self, master):
        """Initializes the main application window and game components."""
        self.master = master
        master.title("Tic-Tac-Toe")
        master.geometry("800x600")

        # --- State Variables ---
        self.board = []  # Stores the mark ('X', 'O', or 0) for each cell (0-8)
        self.buttons = []  # Stores references to the Tkinter Button widgets
        self.current_player = self.PLAYER_X
        self.moves_made = 0
        self.game_over = False

        # --- Setup ---
        self._create_widgets()
        self._init_game_state()

    def _create_widgets(self):
        """Creates and lays out all UI elements."""
        # Console Label for status messages
        self.console = tk.Label(self.master, width=40, height=2, text="X moves first.")
        self.console.grid(row=0, column=3, columnspan=3, pady=10)

        # Frame for the 3x3 game board grid
        board_frame = tk.Frame(self.master)
        board_frame.grid(row=1, column=0, columnspan=3, padx=20, pady=20)

        # Create 9 buttons in a loop
        for i in range(9):
            button = tk.Button(
                board_frame,
                width=4,
                height=2,
                bg="#f0f0f0",
                font=('Verdana', 20, 'bold'),
                command=lambda idx=i: self.handle_click(idx)
            )
            r, c = divmod(i, 3)  # Calculate row and column from index
            button.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
            self.buttons.append(button)

        # Control Buttons
        restart_button = tk.Button(self.master, bg="#ff6b6b", command=self.restart_game, text="Restart Game",
                                   font=('Verdana', 10))
        restart_button.grid(column=3, row=1, padx=10, pady=10, sticky="n")

        info_button = tk.Button(self.master, bg="#6b6bff", command=self.show_info, text="Info", font=('Verdana', 10))
        info_button.grid(column=3, row=2, padx=10, pady=10, sticky="n")

    def _init_game_state(self):
        """Resets the game state and UI to initial values."""
        self.board = [self.EMPTY_CELL] * 9
        self.current_player = self.PLAYER_X
        self.moves_made = 0
        self.game_over = False

        # Reset button appearance
        for button in self.buttons:
            button.config(text="", bg="#f0f0f0", state=tk.NORMAL)

        self.console.config(text=f"Player {self.current_player}'s turn.")

    def _show_end_message(self, title, message):
        """Handles the game end announcement and restart."""
        messagebox.showinfo(title, message)
        self.restart_game()  # Auto-restart

    def _get_winner(self):
        """Checks for a winner by iterating over all winning combinations."""
        for c1, c2, c3 in self.WINNING_COMBINATIONS:
            # Check if all three cells are the same AND not empty
            mark = self.board[c1]
            if mark != self.EMPTY_CELL and mark == self.board[c2] and mark == self.board[c3]:
                return mark  # Return the winning mark ('X' or 'O')
        return None

    def _check_game_status(self):
        """Checks for win, draw, or continues the game."""
        winner = self._get_winner()

        if winner:
            self.game_over = True
            # Disable buttons to prevent further moves
            for button in self.buttons:
                button.config(state=tk.DISABLED)

            player_name = "First Player (X)" if winner == self.PLAYER_X else "Second Player (O)"
            self._show_end_message("Game Over", f"{player_name} wins!")

        elif self.moves_made == 9:
            self.game_over = True
            self._show_end_message("Game Over", "It's a draw!")

    def handle_click(self, index):
        """
        A single function to handle clicks on any of the 9 buttons.
        """
        # Guard Clauses
        if self.game_over or self.board[index] != self.EMPTY_CELL:
            self.console.config(text="Cell already taken or game is over. Please restart.")
            return

        #1. Update Game Logic (Model)
        current_mark = self.current_player
        self.board[index] = current_mark
        self.moves_made += 1

        #2. Update UI (View)
        button = self.buttons[index]
        button.config(
            text=current_mark,
            bg="#34c759" if current_mark == self.PLAYER_X else "#5ac8fa",
            state=tk.DISABLED
        )
        self.console.config(text="")  # Clear previous error/info message

        #3. Check Status and Switch Turn
        self._check_game_status()

        if not self.game_over:
            # Switch player
            self.current_player = self.PLAYER_O if self.current_player == self.PLAYER_X else self.PLAYER_X
            self.console.config(text=f"Player {self.current_player}'s turn.")


    def restart_game(self):
        """Restarts the game and resets the UI."""
        self._init_game_state()

    def show_info(self):
        """Displays game information in the console area."""
        self.console.config(
            text="First player is X, second is O.\nThe game automatically restarts after a win or draw."
        )


# --- Main Application Execution ---
if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToeGame(root)
    root.mainloop()

