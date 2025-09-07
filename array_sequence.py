class Array_Sequence():
    def __init__(self):
        self.array = []
        self.size = 0 

    def __len__(self):
        return self.size
    
    def build(self, X):
        self.array = [element for element in X]
        self.size = len(X)

    def __iter__(self):
        yield from self.array

    def get_at(self, i):
        return self.array[i]
    
    def set_at(self, i, x):
        self.array[i] = x

    def insert_first(self, x):
        self.insert_at(0, x)

    def delete_first(self):
        self.delete_at(0)

    def insert_last(self,x):
        self.insert_at(len(self), x)

    def delete_last(self):
        self.delete_at(len(self)-1)

    def _copy_forward(self, source_start, nums, target, target_start):
        for k in range(nums):
            target[target_start+k] = self.array[source_start+k]

    def insert_at(self, i, x):
        n = len(self)
        A = [None] * (n+1)

        try:
            self._copy_forward(0, i, A, 0)
            A[i] = x
            self._copy_forward(i, n-i, A, i+1)
            self.build(A)
        except IndexError:
            print('Invalid index in insert_at')

    def delete_at(self, i):
        n = len(self)
        A = [None] * (n-1)

        try:
            self._copy_forward(0, i, A, 0)
            x = self.array[i]
            self._copy_forward(i+1, n-i-1, A, i)
            self.build(A)
            return x
        except IndexError:
            print('Invalid index in delete_at')
