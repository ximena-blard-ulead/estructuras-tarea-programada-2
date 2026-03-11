class QueueOverflowError(Exception):
    pass

class Cola:

    def __init__(self, capacity):
        self.__capacity = capacity
        self.__items = [None] * capacity
        self.__head = 0
        self.__top = -1
        self.__size = 0

    def enqueue(self, item):
        if self.is_full():
            raise QueueOverflowError("La cola está llena")
        
        self.__top = (self.__top + 1) % self.__capacity #esto la hace circular
        self.__items[self.__top] = item
        self.__size += 1

    def is_full(self):
        return self.__size == self.__capacity
    
    def dequeue(self):
        if not self.is_empty():
            item = self.__items[self.__head]
            self.__items[self.__head] = None
            self.__head = (self.__head + 1) % self.__capacity
            self.__size -= 1
            return item

    def is_empty(self):
        return self.__size == 0

    def print_it(self):
        print(self.__items)