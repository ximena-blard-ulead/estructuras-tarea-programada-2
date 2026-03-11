from __future__ import annotations

class Persona: 

    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    def get_edad(self):
        return self.__edad

    # ya este no me sirve para lo que pide la tarea
    # def prioridad(self, other):
    #     return True if self.edad > other.edad else False

    def __str__(self):
        return f"{self.__nombre}, ({self.__edad})"