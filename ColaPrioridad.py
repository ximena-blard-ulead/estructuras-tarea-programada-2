class ColaPrioridad:

    def __init__(self):
        self.__items = []

    def is_empty(self):
        return len(self.__items)== 0

    def enqueue(self, item):
        if self.is_empty():
            self.__items.append(item)
            return
        
        inserted = False

        for i in range(len(self.__items)):
            if item.prioridad(self.__items[i]):
                self.__items.insert(i, item)
                inserted = True
                break

        if not inserted:
            self.__items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.__items.pop(0)