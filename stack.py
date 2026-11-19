class stack:
    def __init__(self, size):
        self.size = size
        self.vector = [None for _ in range(self.size)]
        self.top = 0


    def isEmpty(self):
        if self.vector[0] is None:
            return True
        return False


    def isFull(self):
        if self.vector[self.size - 1] is None:
            return False
        return True
    

    def push(self, value):
        if not self.isFull():
            self.vector[self.top] = value
            self.top += 1

            return 0
        return -1
    

    def pull(self):
        if not self.isEmpty():
            x = self.vector[self.top - 1]
            self.vector[self.top - 1] = None
            self.top -= 1

            return x
        return -1
    
    def getLast(self):
        return self.vector[self.top - 1]
