import unittest
from player import Player
from board import Board

class TestPlayer(unittest.TestCase):

    def test_board_starts_empty(self):
        board = Board()

        self.assertEqual(
            board.grid,
            [['-', '-', '-'],
             ['-', '-', '-'],
             ['-', '-', '-']]
        )
        
    def test_spot_invalid(self):
        board = Board()

        board.place_mark(0, 0, 'X')
        
        self.assertFalse(board.place_mark(0, 0, 'O'))

    def test_mark_spot(self):
        board = Board()

        self.assertTrue(board.place_mark(1, 1, 'X'))
        self.assertEqual(board.grid[1][1], 'X')


    def test_row_winner(self):
        board = Board()

        board.place_mark(0, 0, 'X')
        board.place_mark(0, 1, 'X')
        board.place_mark(0, 2, 'X')

        self.assertTrue(board.check_winner('X'))

    def test_column_winner(self):
        board = Board()

        board.place_mark(0, 0, 'O')
        board.place_mark(0, 1, 'X')
        board.place_mark(0, 2, 'X')

        self.assertEqual(board.check_winner('O'), True)

    def test_diagonal_winner(self):
        board = Board()

        board.place_mark(0, 0, 'X')
        board.place_mark(1, 1, 'X')
        board.place_mark(2, 2, 'X')

        self.assertTrue(board.check_winner('X'))

    def test_other_diagonal_winner(self):
        board = Board()

        board.place_mark(0, 2, 'O')
        board.place_mark(1, 1, 'O')
        board.place_mark(2, 0, 'O')

        self.assertTrue(board.check_winner('O'))

    def test_no_winner(self):
        board = Board()

        board.place_mark(0, 0, 'X')
        board.place_mark(0, 1, 'O')

        self.assertFalse(board.check_winner('X'))

if __name__ == '__main__':
    unittest.main()