from dynamic_array_sequence import DynamicArraySequence

class Something:
    def __init__(self, key, item):
        self.key = key
        self.item = item

class SetSequence(DynamicArraySequence):
    def __init__(self):
        super().__init__()

    def find(self, k):
        for x in self:
            if x.key == k:
                return x.item
            
    def insert(self, x: Something):
        # order by increment
        position_to_insert = 0
        for e in self:
            if e.key == x.key:
                e.item = x.item
                return
            
            if e.key < x.key:
                position_to_insert += 1

            if e.key > x.key:
                self.insert_at(position_to_insert, x)
                return
            
        self.insert_last(x)
                
    def delete(self, k):
        for idx, e in enumerate(self):
            if e.key == k:
                return self.delete_at(idx)

        return None

    def find_min(self):
        if not self:
            return None
        return self.array[0].item
    
    def find_max(self):
        if not self:
            return None
        return self.array[len(self)-1].item
    
    def find_next(self, k):
        for e in self:
            if e.key > k:
                return e.item
            
        return None
    
    def find_prev(self, k):
        for e in reversed(self):
            if e.key < k:
                return e.item
            
        return None

# class factory
def Set_from_seq(seq):
    class set_from_seq:
        def __init__(self):
            self.S = seq()

        def __len__(self):
            return len(self.S)

        def __iter__(self):
            yield from self.S

        def build(self, X):
            self.S.build(X)

        def find(self, k):
            for idx in enumerate(self):
                if self.S.get_at(idx).key == k:
                    return self.S.set_at(idx, k)
                
            return None
        
        def find_min(self):
            out = None
            for idx in enumerate(self):
                item = self.S.get_at(idx).item
                if (out == None) or (item < out):
                    out = item

            return out

        def find_max(self):
            out = None
            for idx in enumerate(self):
                item = self.S.get_at(idx).item
                if (out == None) or (item > out):
                    out = item

            return out

        def find_prev(self, k):
            out = None
            for e in self:
                if (out == None) or (e.key < k):
                    if out.key < e.key:
                        out = e

            return out

        def find_next(self, k):
            out = None
            for e in self:
                if (out == None) or (e.key > k):
                    if out.key > e.key:
                        out = e
            
            return out

        def iter_ord(self):
            x = self.find_min()
            while x:
                yield x
                x = self.find_next(x.key)

        def insert(self, x):
            # update existing element's item with x.item
            # O(n^2) when implemented as linked list
            for idx in range(len(self)):
                if self.S.get_at(idx).key == x.key: # reuse inferface of sequence
                    self.S.set_at(idx, x.item) 
                    return
                
            # O(n) whether implemented by array or linked list
            for e in self:
                if e.key == x.key:
                    e.item = x.item
                    return
        
            # add new x
            self.S.insert_last(x)

        def delete(self, k):
            # delete existing element with key k
            for idx in range(len(self)):
                if self.S.get_at(idx).key == k:
                    return self.S.delete_at(idx)

            # if there is not element with key k, return None
            return None


    return set_from_seq
