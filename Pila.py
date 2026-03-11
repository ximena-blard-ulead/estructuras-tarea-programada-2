class Pila:

    def __init__(self, capacity):
        self.__capacity = capacity
        self.__items = []

    def push(self, item):
        if not self.is_full():
            self.__items.append(item)

    def is_full(self):
        return len(self.__items) >= self.__capacity

    def peek(self): #me retorna el que esta en el tope
        if not self.is_empty():
            return self.__items[-1]

    def is_empty(self):
        return len(self.__items) == 0

    def print_it(self):
        print(self.__items)

    def pop(self):
        if not self.is_empty():
            return self.__items.pop()