class dynaic_array_sequence():
    def __init__(self):
        self.size = 0
        self.array = []
        self.r = 2
        self.compute_bound()

    def __len__(self):
        return self.size

    def __iter__(self):
        for idx in range(len(self)):
            yield self.array[idx]

    def _resize(self, n):
        if self.lower < n and n < self.upper:
            return
        
        m = max(n, 1) * 2 # 삭제연산 후 크기가 최소 2가 되도록 보장
        new_array = [None]  * m
        self._copy_forward(0, len(self), new_array, 0)
        self.array = new_array
        self._compute_bound()

    def _copy_forward(self, source_start, nums, target, target_start):
        for k in range(nums):
            target[target_start+k] = self.array[source_start+k]

    def _copy_backward(self, source_start, nums, target, target_start):
        for k in range(nums-1, -1, -1):
            target[target_start+k] = self.array[source_start+k]

    def _compute_bound(self):
        self.upper = len(self.array)
        self.lower = len(self.array) // (self.r * self.r)

    def build(self, X):
        for x in X:
            self.insert_last(x)

    def get_at(self, i):
        return self.array[i]
    
    def set_at(self, i, x):
        self.array[i] = x

    def insert_at(self, i, x):
        self._resize(len(self)+1)
        self._copy_backward(i, len(self)-i, self.array, i+1)
        self.array[i] = x
        self.size += 1

    def delete_at(self, i):
        self._copy_forward(i+1, len(self)-i-1, self.array, i)
        self.array[len(self)-1] = None
        self.size -= 1
        self._resize(len(self)-1)

    def insert_first(self, x):
        self.insert_at(0, x)

    def delete_first(self):
        self.delete_at(0)

    def insert_last(self, x):
        self.insert_at(len(self), x)

    def delete_last(self):
        self.delete_at(len(self)-1)
