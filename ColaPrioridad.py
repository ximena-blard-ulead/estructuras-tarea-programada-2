class ColaPrioridad:

    def __init__(self):
        self.__items = []

    def is_empty(self):
        return len(self.__items) == 0

    def enqueue(self, persona):
        if persona.get_edad() >= 65:
            index = 0
            while index < len(self.__items) and self.__items[index].get_edad() >= 65:
                index += 1
            self.__items.insert(index, persona)
        else:
            # personas menores van al final
            self.__items.append(persona)

    def dequeue(self):
        if not self.is_empty():
            return self.__items.pop(0)