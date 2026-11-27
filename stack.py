class stack:
    def __init__(self, size):
        self.size = size
        self.__vector = [None] * size
        self.top = 0


    def isEmpty(self):
        if self.__vector[0] is None:
            return True
        return False


    def isFull(self):
        if self.__vector[self.size - 1] is None:
            return False
        return True
    

    def push(self, value):
        if not self.isFull():
            self.__vector[self.top] = value
            self.top += 1

            return 0
        return -1
    

    def pull(self):
        if not self.isEmpty():
            x = self.__vector[self.top - 1]
            self.__vector[self.top - 1] = None
            self.top -= 1

            return x
        return -1
    
    def getLast(self):
        return self.__vector[self.top - 1]
