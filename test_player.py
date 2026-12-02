# Jasmine K, Andre J
# CS333
# Activity 4

import unittest

from player import Player


class PlayerTest(unittest.TestCase):
    def test_playerInput(self):
        player = Player()
        player.input = 3
        player.symbol = "X"
        self.assertTrue(player.playerInput(player.symbol))

    def test_playerInputOutsideGrid(self):
        player = Player()
        player.playerInput = 10
        self.assertNotIn(player.playerInput, player.board.array)

    def test_turnPerPlayer1(self):
        player = Player()
        oddNumbers = [1, 3, 5, 7, 9]
        self.assertIn(player.turn, oddNumbers)

    def test_turnPerPlayer2(self):
        player = Player()
        player.turn = 2
        evenNumbers = [2, 4, 6, 8]
        self.assertIn(player.turn, evenNumbers)

    
if __name__ == '__main__':
    unittest.main()
