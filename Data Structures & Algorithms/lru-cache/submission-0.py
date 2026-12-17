class Node:
    def __init__(self,k,v):
        self.key = k
        self.value = v
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.left = Node(0,0)
        self.right = Node(0,0)

        self.left.next = self.right
        self.right.prev = self.left
        self.cache = {}
    
    # insert at (end) most recent used
    def insert(self,node):
        prev = self.right.prev
        next = self.right
        node.prev = prev
        node.next = next
        prev.next = node
        next.prev = node
        
    #remove node from list
    def remove(self,node):
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev

    def get(self, key: int) -> int:
        if key in self.cache:
            #remove from least used and add it to end most used
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            #cache[key] is pointer
            return self.cache[key].value
        return -1
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key,value)
        self.insert(self.cache[key])
        if len(self.cache) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
