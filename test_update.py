# Jasmine K, Andre J
# CS333
# Activity 4

import unittest

from update import Update


class UpdateTest(unittest.TestCase):
    def test_updateBoard(self):
        update = Update()
        update.updateBoard(1, "X")
        self.assertEqual(update.board.array[1], "X")

    def test_winBoardHorizontally(self):
        update = Update()
        update.board.array[0] = "X"
        update.board.array[1] = "X"
        update.board.array[2] = "X"
        self.assertTrue(update.winBoard())

    def test_winBoardVertically(self):
        update = Update()
        update.board.array[0] = "X"
        update.board.array[3] = "X"
        update.board.array[6] = "X"
        self.assertTrue(update.winBoard())

    def test_winBoardDiagonally(self):
        update = Update()
        update.board.array[0] = "X"
        update.board.array[4] = "X"
        update.board.array[8] = "X"
        self.assertTrue(update.winBoard())


    
if __name__ == '__main__':
    unittest.main()
