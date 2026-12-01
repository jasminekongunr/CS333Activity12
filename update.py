# Jasmine K, Andre J
# CS333
# Activity 4

from board import Board
from player import Player

class Update():
    def __init__(self):
        self.board = Board()
        self.player = Player()
    
    def updateBoard(self, number, symbol):
        if 1 <= number <= 9:
            self.board.array[number] = symbol
            return True 
        return False

    def winBoard(self):
        # checking horizontal wins
        for i in range(0, 8, 3):
            row = self.board.array[i : i + 3]
            if row[0] in ["X", "O"] and row[0] == row[1] == row[2]:
                return True
        #checking vertical wins
        if self.board.array[0] == self.board.array[3] == self.board.array[6]:
            return True
        if self.board.array[1] == self.board.array[4] == self.board.array[7]:
            return True
        if self.board.array[2] == self.board.array[5] == self.board.array[8]:
            return True
        # checking diagonal wins
        if self.board.array[0] == self.board.array[4] == self.board.array[8]:
            return True
        if self.board.array[2] == self.board.array[4] == self.board.array[6]:
            return True
        return False

