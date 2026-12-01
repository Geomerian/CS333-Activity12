class Board:

    def __init__(self):
        self.grid = [["-" for _ in range(3)] for _ in range(3)]

    def is_valid_move(self, row, col):
        pass

    def place_mark(self, row, col, mark):
        pass

    def is_full(self):
        pass

    def check_winner(self, mark):
        pass

    def display(self):
        pass