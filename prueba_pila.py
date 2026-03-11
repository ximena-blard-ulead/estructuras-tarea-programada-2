from Pila import Pila

mi_pila = Pila(5)

print(f"la pila esta vacia? {mi_pila.is_empty()}")
mi_pila.print_it()
mi_pila.push("hola")
print(f"la pila esta vacia? {mi_pila.is_empty()}")
mi_pila.print_it()

mi_pila.push(4)
mi_pila.push([])
mi_pila.print_it()

output = mi_pila.peek()
mi_pila.print_it()
print(output)

output = mi_pila.pop()
mi_pila.print_it()
print(output)