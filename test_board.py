# Jasmine K, Andre J
# CS333
# Activity 4

import unittest

from board import Board


class BoardTest(unittest.TestCase):
    def test_3x3Board(self):
        board = Board()
        total_indices = len(board.array)
        self.assertEqual(total_indices, 9)
        
    def test_displayBoard(self):
        board = Board()
        self.assertIsNone(board.displayBoard()) # displaying the board should not return anything, therefore we used assertIsNone

    
if __name__ == '__main__':
    unittest.main()
