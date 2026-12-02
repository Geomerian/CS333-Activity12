import unittest
from player import Player

class TestPlayer(unittest.TestCase):

    def test_player_column(self):
        samplePlayer = Player(1, 2)
        samplePlayer.promptColumn(3)
        self.assertEqual(samplePlayer.column, 3)

    def test_player_row(self):
        samplePlayer = Player(2, 1)
        samplePlayer.promptRow(3)
        self.assertEqual(samplePlayer.row, 3)


if __name__ == '__main__':
    unittest.main()