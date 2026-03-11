import unittest
from Pila import Pila, StackOverflowError

# Verificar lo siguiente:
# que la pila empiece vacía
# que funcione push(), pop(), y peek()
# y que se eleva el error

class TestPila(unittest.TestCase):

    def setUp(self):
        # se ejecuta antes de cada test
        self.pila = Pila(3)

    def test_pila_inicia_vacia(self):
        self.assertTrue(self.pila.is_empty())

    def test_push_agrega_elemento(self):
        self.pila.push("hola")
        self.assertFalse(self.pila.is_empty())
        #verifica que el tope de la pila sea igual a "hola"
        self.assertEqual(self.pila.peek(), "hola")

    def test_pop_respeta_LIFO(self):
        self.pila.push(1)
        self.pila.push(2)
        self.pila.push(3)

        self.assertEqual(self.pila.pop(), 3)
        self.assertEqual(self.pila.pop(), 2)
        self.assertEqual(self.pila.pop(), 1)

    def test_peek(self):
        self.pila.push("a")
        self.pila.push("b")

        self.assertEqual(self.pila.peek(), "b")
        self.assertEqual(self.pila.peek(), "b")  # sigue siendo el mismo

    def test_stack_overflow(self):
        self.pila.push(1)
        self.pila.push(2)
        self.pila.push(3)

        with self.assertRaises(StackOverflowError):
            self.pila.push(4)

if __name__ == "__main__":
    unittest.main()