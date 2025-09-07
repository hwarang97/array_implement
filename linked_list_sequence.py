class Node():
    def __init__(self, item, next = None):
        self.item = item
        self.next = next

    def _later_node(self, i):
        if i == 0:
            return self
        assert self.next
        return self.next._later_node(i-1)

class Linked_List_Sequence():
    def __init__(self):
        self.head = None
        self.size = 0

    def __len__(self):
        return self.size

    def __iter__(self):
        node = self.head
        # while(node is not None):
        while node:
            yield node.item
            node = node.next

    def build(self, X):
        # node = None
        # for x in X:
        #     if (len(self) == 0):
        #         self.head = Node(x)
        #         node = self.head
        #     else:
        #         node.next = Node(x)
        #         node = node.next
        #     self.size += 1

        for x in reversed(X):
            self.insert_first(x)

    def get_at(self, i):
        return self.head._later_node(i).item
    
    def set_at(self, i, x):
        self.head._later_node(i).item = x

    def insert_at(self, i, x):
        if i == 0:
            self.insert_first()
            return
        
        prev_node = self.head._later_node(i-1)
        new_node = Node(x, prev_node.next)
        prev_node.next = new_node
        self.size += 1

    def delete_at(self, i):
        if i == 0:
            self.delete_first()
            return 
        
        prev_node = self.head._later_node(i-1)
        prev_node.next = prev_node.next.next
        self.size -= 1

    def insert_first(self, x):
        new_node = Node(x, self.head)
        self.head = new_node
        self.size += 1

    def delete_first(self):
        self.head = self.head.next
        self.size -= 1

    def insert_last(self, x):
        last_node = self.head._later_node(len(self)-1)
        last_node.next = Node(x)
        self.size += 1

    def delete_last(self):
        last_node = self.head._later_node(len(self)-2)
        last_node.next = None
        self.size -= 1
