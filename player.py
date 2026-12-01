# Jasmine K, Andre J
# CS333
# Activity 4

from board import Board

class Player():
    def __init__(self):
        self.symbol = ""
        self.input = ""
        self.turn = 1
        self.board = Board()
    
    def playerInput(self, symbol):
        if 1 <= self.input <= 9:
            return True
        else:
            print("Invalid number.")
            return False

    def playerTurn(self, symbol):
        odd = [1, 3, 5, 7, 9]
        if self.turn in odd:
            print("Player 1, it is your turn.")
            self.playerInput("X")
            self.turn += 1
            return True

        even = [2, 4, 6, 8]
        if self.turn in even:
            print("Player 2, it is your turn.")
            self.playerInput("O")
            self.turn += 1
            return True

        return False
 
