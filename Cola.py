class Cola:

    def __init__(self, capacity):
        self.__capacity = capacity
        self.__items = []

    def enqueue(self, item):
        if not self.is_full():
            self.__items.append(item)

    def is_full(self):
        return len(self.__items) >= self.__capacity
    
    def dequeu(self):
        if not self.is_empty():
            return self.__items.pop(0)

    def is_empty(self):
        return len(self.__items) == 0

    def print_it(self):
        print(self.__items)