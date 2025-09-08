import unittest
from array_sequence import Array_Sequence
from linked_list_sequence import Linked_List_Sequence
from dynamic_array_sequence import DynamicArraySequence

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

class LinkedListSequenceTestCase(unittest.TestCase):

    def setUp(self):
        self.A = Linked_List_Sequence()
        self.A.build([1,2,3,4,5])

    def test_build(self):
        self.assertEqual(len(self.A), 5)
        
        node = self.A.head
        for i in range(len(self.A)):
            self.assertEqual(node.item, i+1)
            node = node.next

        self.assertIsNone(node)

    def test_iter(self):
        out = [1,2,3,4,5]
        for idx, x in enumerate(self.A):
            self.assertEqual(x, out[idx])

    def test_get_at(self):
        self.assertEqual(1, self.A.get_at(0))
        self.assertEqual(2, self.A.get_at(1))
        self.assertEqual(3, self.A.get_at(2))
        self.assertEqual(4, self.A.get_at(3))
        self.assertEqual(5, self.A.get_at(4))
        # self.assertEqual(6, self.A.get_at(5))

    def test_set_at(self):
        self.A.set_at(2, 100) 
        self.assertEqual(100, self.A.get_at(2))

    def test_insert_at(self):
        self.A.insert_at(2, 100)
        self.assertEqual(100, self.A.get_at(2))
        self.assertEqual(6, len(self.A))

    def test_delete_at(self):
        self.A.delete_at(2)
        A = [1,2,4,5]
        for idx, x in enumerate(self.A):
            self.assertEqual(A[idx], x)
        self.assertEqual(4, len(self.A))

    def test_insert_first(self):
        A = [100,1,2,3,4,5]
        self.A.insert_first(100)
        for idx, x in enumerate(self.A):
            self.assertEqual(A[idx], x)
        self.assertEqual(6, len(self.A))

    def test_delete_first(self):
        A = [2,3,4,5]
        self.A.delete_first()
        for idx, x in enumerate(self.A):
            self.assertEqual(A[idx], x)
        self.assertEqual(4, len(self.A))

    def test_insert_last(self):
        A = [1,2,3,4,5,100]
        self.A.insert_last(100)
        for idx, x in enumerate(self.A):
            self.assertEqual(A[idx], x)
        self.assertEqual(6, len(self.A))

    def test_delete_last(self):
        A = [1,2,3,4]
        self.A.delete_last()
        for idx, x in enumerate(self.A):
            self.assertEqual(A[idx], x)
        self.assertEqual(4, len(self.A))

class DynamicArraySequenceTestCase(unittest.TestCase):
    def setUp(self):
        self.A = DynamicArraySequence()
        self.A.build([1,2,3,4,5])
    
    def test_build(self):
        self.assertEqual(len(self.A), 5)
        self.assertEqual(self.A.array, [1,2,3,4,5,None,None,None])
        
    def test_insert_at(self):
        self.A.insert_at(0, 100)
        self.assertEqual(self.A.array, [100,1,2,3,4,5,None,None])

        self.A.insert_at(3, 101)
        self.assertEqual(self.A.array, [100,1,2,101,3,4,5,None])

        self.A.insert_at(len(self.A), 102)
        self.assertEqual(self.A.array, [100,1,2,101,3,4,5,102,None,None,None,None,None,None,None,None])

    def test_insert_first(self):
        self.A.insert_first(100)
        self.assertEqual(self.A.array, [100,1,2,3,4,5,None,None])

    def test_insert_last(self):
        self.A.insert_last(100)
        self.assertEqual(self.A.array, [1,2,3,4,5,100,None,None])

    def test_delete_first(self):
        self.A.delete_first()
        self.assertEqual(self.A.array, [2,3,4,5,None,None,None,None])

    def test_resize(self):
        # allocation is half as large
        for _ in range(3):
            self.A.delete_first()
        self.assertEqual(self.A.array, [4,5,None,None])

if __name__ == '__main__':
    unittest.main()
