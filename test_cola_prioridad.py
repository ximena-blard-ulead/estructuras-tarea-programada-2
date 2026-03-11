import unittest
from ColaPrioridad import ColaPrioridad
from Persona import Persona

class TestColaPrioridad(unittest.TestCase):

    def setUp(self):
        self.cola = ColaPrioridad()

    def test_cola_inicia_vacia(self):
        self.assertTrue(self.cola.is_empty())

    def test_enqueue(self):
        p = Persona("Ana", 70)
        self.cola.enqueue(p)

        self.assertFalse(self.cola.is_empty())

    def test_prioridad(self):
        self.cola.enqueue(Persona("Carlos", 40))
        self.cola.enqueue(Persona("Ana", 70))
        self.cola.enqueue(Persona("María", 30))
        self.cola.enqueue(Persona("Ximena", 85))
        self.cola.enqueue(Persona("Mia", 21))

        self.assertEqual(str(self.cola.dequeue()), "Ana, (70)")
        self.assertEqual(str(self.cola.dequeue()), "Ximena, (85)")
        self.assertEqual(str(self.cola.dequeue()), "Carlos, (40)")
        self.assertEqual(str(self.cola.dequeue()), "María, (30)")
        self.assertEqual(str(self.cola.dequeue()), "Mia, (21)")

if __name__ == "__main__":
    unittest.main(verbosity=2)