class Board:

    def __init__(self):
        self.grid = [["-" for _ in range(3)] for _ in range(3)]

    def is_valid_move(self, row, col):
        """Return True if the position is inside the board and empty."""
        if row < 0 or row >= 3 or col < 0 or col >= 3:
            return False

        return self.grid[row][col] == '-'

    def place_mark(self, row, col, mark):
        """Place X or O on the board."""
        if not self.is_valid_move(row, col):
            return False
        self.grid[row][col] = mark
        return True

    def is_full(self):
        """Return True if there are no empty spaces."""
        for row in self.grid:
            if "-" in row:
                return False
        return True

    def check_winner(self, mark):
        """Return True if mark has three in a row."""
        for row in self.grid:
            if row[0] == mark and row[1] == mark and row[2] == mark:
                return True

        for col in range(3):
            if (
                self.grid[0][col] == mark
                and self.grid[1][col] == mark
                and self.grid[2][col] == mark
            ):
                return True

        if (
            self.grid[0][0] == mark
            and self.grid[1][1] == mark
            and self.grid[2][2] == mark
        ):
            return True

        if (
            self.grid[0][2] == mark
            and self.grid[1][1] == mark
            and self.grid[2][0] == mark
        ):
            return True

        return False

    def display(self):
        """Return a string representation of the board."""
        return (
            f"{self.grid[0][0]} | {self.grid[0][1]} | {self.grid[0][2]}\n"
            f"--+---+--\n"
            f"{self.grid[1][0]} | {self.grid[1][1]} | {self.grid[1][2]}\n"
            f"--+---+--\n"
            f"{self.grid[2][0]} | {self.grid[2][1]} | {self.grid[2][2]}"
        )

    def reset(self):
        """Reset the game to its initial state."""
        self.grid = [["-" for _ in range(3)] for _ in range(3)]
    
    def is_game_over(self):
        """Return True if there is a winner or the board is full."""
        return (
            self.check_winner('X')
            or self.check_winner('O')
            or self.is_full()
        )

    def get_winner(self):
        pass
    
    def get_current_player(self):
        pass