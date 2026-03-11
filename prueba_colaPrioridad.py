from Persona import Persona
from ColaPrioridad import ColaPrioridad

una = Persona("Carlos", 40)
dos = Persona("Ana", 70)
tres = Persona("Luis", 30)
cuatro = Persona("Marta", 80)
cinco = Persona("Sofia", 65)

cola = ColaPrioridad()

print(f"La cola esta vacia? {cola.is_empty()}")
cola.enqueue(una)
cola.enqueue(dos)
cola.enqueue(tres)
cola.enqueue(cuatro)
print(f"La cola esta vacia? {cola.is_empty()}")
cola.enqueue(cinco)
while not cola.is_empty():
    print(cola.dequeue())
print(f"La cola esta vacia? {cola.is_empty()}")


