class Player:

    def __init__(self, row, column):
        self.row = row
        self.column = column

    def __str__(self):
        return ""

    def promptRow(self, row):
        self.row = int(input("Enter the row: "))
        while (self.row < 0 or self.row > 3):
            self.row = int(input("Enter the row: "))
        return self.row

    def promptColumn(self, column):
        self.column = int(input("Enter the column: "))
        while (self.column < 0 or self.column > 3):
            self.column = int(input("Enter the column: "))
        return self.column

