from __future__ import annotations

class Persona: 

    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.edad = edad

    def prioridad(self, other):
        return True if self.edad > other.edad else False

    def __str__(self):
        return f"{self.__nombre}, ({self.edad})"