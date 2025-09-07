import unittest
from array_sequence import Array_Sequence

class ArraySequenceTestCase(unittest.TestCase):

    def setUp(self):
        self.A = Array_Sequence()
        self.A.build([1,2,3,4,5])

    def test_build(self):
        self.assertEqual(len(self.A), 5)
        self.assertEqual(self.A.array, [1,2,3,4,5])

        self.A.build([])
        self.assertEqual(len(self.A), 0)
        self.assertEqual(self.A.array, [])

    def test_iter_seq(self):
        gen = self.A.__iter__()
        self.assertEqual(1, next(gen))
        self.assertEqual(2, next(gen))
        self.assertEqual(3, next(gen))
        self.assertEqual(4, next(gen))
        self.assertEqual(5, next(gen))

    def test_get_at(self):
        self.assertEqual(3, self.A.get_at(2))

    def test_insert_first(self):
        self.A.insert_first(100)
        self.assertEqual(self.A.array, [100,1,2,3,4,5])

        self.A.build([])
        self.A.insert_first(100)
        self.assertEqual(self.A.array, [100])

    def test_delete_first(self):
        self.A.delete_first()
        self.assertEqual(self.A.array, [2,3,4,5])
        self.assertEqual(len(self.A), 4)

        # handle StopIteration
        self.A.build([])
        self.A.delete_first()
        self.assertEqual(self.A.array, [])
        self.assertEqual(len(self.A), 0)

    def test_insert_last(self):
        self.A.insert_last(100)
        self.assertEqual(self.A.array, [1,2,3,4,5,100])
        self.assertEqual(len(self.A), 6)

    def test_delete_last(self):
        self.A.delete_last()
        self.assertEqual(self.A.array, [1,2,3,4])
        self.assertEqual(len(self.A), 4)

        self.A.build([])
        self.A.delete_last()
        self.assertEqual(self.A.array, [])
        self.assertEqual(len(self.A), 0)

    def test_insert_at(self):
        self.A.insert_at(2, 100)
        self.assertEqual(self.A.array, [1,2,100,3,4,5])
        self.assertEqual(len(self.A), 6)

        # index out of range
        self.A.insert_at(10, 1000)
        self.assertEqual(self.A.array, [1,2,100,3,4,5])
        self.assertEqual(len(self.A), 6)

        # index out of range
        self.A.build([])
        self.A.insert_at(1, 100)

    def test_delete_at(self):
        self.assertEqual(self.A.delete_at(2), 3)
        self.assertEqual(self.A.array, [1,2,4,5])
        self.assertEqual(len(self.A), 4)

if __name__ == '__main__':
    unittest.main()
