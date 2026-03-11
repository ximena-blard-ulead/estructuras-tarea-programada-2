import unittest
from Cola import Cola, QueueOverflowError


class TestCola(unittest.TestCase):

    def setUp(self):
        self.cola = Cola(3)

    def test_cola_inicia_vacia(self):
        self.assertTrue(self.cola.is_empty())

    def test_enqueue_agrega_elemento(self):
        self.cola.enqueue(10)
        self.assertFalse(self.cola.is_empty())

    def test_dequeue_respeta_FIFO(self):
        self.cola.enqueue(1)
        self.cola.enqueue(2)
        self.cola.enqueue(3)

        self.assertEqual(self.cola.dequeue(), 1)
        self.assertEqual(self.cola.dequeue(), 2)
        self.assertEqual(self.cola.dequeue(), 3)

    def test_cola_circular(self):
        self.cola.enqueue(1)
        self.cola.enqueue(2)
        self.cola.enqueue(3)

        self.assertEqual(self.cola.dequeue(), 1)

        self.cola.enqueue(4)

        self.assertEqual(self.cola.dequeue(), 2)
        self.assertEqual(self.cola.dequeue(), 3)
        self.assertEqual(self.cola.dequeue(), 4)

    def test_queue_overflow(self):
        self.cola.enqueue(1)
        self.cola.enqueue(2)
        self.cola.enqueue(3)

        with self.assertRaises(QueueOverflowError):
            self.cola.enqueue(4)


if __name__ == "__main__":
    unittest.main(verbosity=2)