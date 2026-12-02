import unittest
from player import Player
from unittest.mock import patch

class TestPlayer(unittest.TestCase):

    @patch('builtins.input', return_value='3')
    def test_player_column(self, mock_input):
        samplePlayer = Player(1, 2)
        samplePlayer.promptColumn(3)
        self.assertEqual(samplePlayer.column, 3)

    @patch('builtins.input', return_value='3')
    def test_player_row(self, mock_input):
        samplePlayer = Player(2, 1)
        samplePlayer.promptRow(3)
        self.assertEqual(samplePlayer.row, 3)


if __name__ == '__main__':
    unittest.main()