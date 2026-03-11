#Investigué si debía crearlo o no pero no encontré nada
#Solo encontré lo siguiente:
#Las excepciones asociadas a la Pila son:
    # OverflowError: cuando un cálculo númerico excede el límite
    # RecursionError: cuando una pila de llamadas se llena por demasiada recursión
# Ninguna de las dos corresponde a una pila de estructura de datos
# y por eso cree el error
class StackOverflowError(Exception):
    pass

class Pila:

    def __init__(self, capacity):
        self.__capacity = capacity
        self.__items = []

    def push(self, item):
        if self.is_full():
            raise StackOverflowError("La pila está llena")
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