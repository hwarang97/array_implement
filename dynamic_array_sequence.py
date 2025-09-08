class DynamicArraySequence():
    def __init__(self):
        # self.array = None
        self.array = [None]
        self.size = 0

    def __len__(self):
        return self.size
    
    def __iter__(self):
        # yield from self.array
        for idx in range(self.size):
            yield self.array[idx]

    def _copy_forward(self, source_start, nums, target, target_start):
        for k in range(nums):
            target[target_start+k] = self.array[source_start+k]

    def _copy_backward(self, source_start, nums, target, target_start):
        for k in range(nums-1, -1, -1):
            target[target_start+k] = self.array[source_start+k]

    def build(self, X):
        # self.array = [x for x in X]
        # self.size = len(self.array)
        # self._resize()

        for x in X:
            self.insert_last(x)

    def get_at(self, i):
        return self.array[i]
    
    def set_at(self, i, x):
        self.array[i] = x

    # def _resize(self):
        # 비율을 보고, 리사이즈를 결정하고 실행한다
        # frac = len(self) / len(self.array)
        # if frac >= 1:
        #     allocation = [None] * (2 * len(self.array))
        #     self._copy_forward(0, len(self), allocation, 0)
        #     self.array = allocation

        # if frac <= 0.25:
        #     allocation = [None] * (len(self.array) >> 1)
        #     self._copy_forward(0, len(self), allocation, 0)
        #     self.array = allocation

    def insert_at(self, i, x):
        # self._copy_backward(i, len(self)-i, self.array, i+1)
        # self.array[i] = x
        # self.size += 1
        # self._resize()

        if len(self) + 1 == len(self.array):
            new_array = [None] * (len(self) + 1) * 2
            self._copy_backward(0, i, new_array, 0)
            new_array[i] = x
            self._copy_backward(i, len(self)-i, new_array, i+1)
            self.array = new_array
            self.size += 1
        
        else:
            self._copy_backward(i, len(self)-i, self.array, i+1)
            self.array[i] = x
            self.size += 1
        
    def delete_at(self, i):
        # self._copy_forward(i+1, len(self)-i-1, self.array, i)
        # self.array[len(self)-1] = None
        # self.size -= 1
        # self._resize()

        if len(self)-1 <= len(self.array) * 0.25:
            new_array = [None] * (len(self.array) >> 1) 
            self._copy_forward(0, i, new_array, i)
            self._copy_forward(i+1, len(self)-i-1, new_array, i)
            self.array = new_array
            self.size -= 1

        else:
            self._copy_forward(i+1, len(self)-1, self.array, i)
            self.array[len(self)-1] = None
            self.size -= 1

    def insert_first(self, x):
        self.insert_at(0, x)

    def delete_first(self):
        self.delete_at(0)

    def insert_last(self, x):
        self.insert_at(len(self), x)

    def delete_last(self):
        self.delete_at(len(self)-1)
