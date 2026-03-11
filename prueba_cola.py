from Cola import Cola

mi_cola = Cola(5)

print(f"la cola esta vacia? {mi_cola.is_empty()}")
mi_cola.enqueue(1)
print(f"la cola esta vacia? {mi_cola.is_empty()}")
mi_cola.print_it()

mi_cola.enqueue("11")
mi_cola.enqueue({})
mi_cola.print_it()

sacado = mi_cola.dequeue()
mi_cola.print_it()
print(f"{sacado}")