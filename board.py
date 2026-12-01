# Jasmine K, Andre J
# CS333
# Activity 4


class Board():
    def __init__(self):
        self.array = [1,2,3,4,5,6,7,8,9]
    
    def displayBoard(self):
        print(str(self.array[0]) + " " + str(self.array[1]) + " " + str(self.array[2]))
        print(str(self.array[3]) + " " + str(self.array[4]) + " " + str(self.array[5]))
        print(str(self.array[6]) + " " + str(self.array[7]) + " " + str(self.array[8])) 