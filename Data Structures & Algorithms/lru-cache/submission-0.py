class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # Maps key to nodes
        
        # Dummy nodes marking the ends of the doubly linked list
        # left.next points to the least recently used node
        # right.prev points to the most recently used node
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    def remove(self, node):
        # Reassign the node's neighbors to point to each other
        node.prev.next, node.next.prev = node.next, node.prev

    def insert(self, node):
        # Connect the new node to its neighbors
        node.prev, node.next = self.right.prev, self.right

        # Connect the neighbors to the new node
        self.right.prev.next = self.right.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            # Move the node to the right side (most recently used)
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        # Remove the existing node if the key already exists
        if key in self.cache:
            self.remove(self.cache[key])
        
        # Create a new node and insert it as the most recently used
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        # If there are too much nodes in the cache
        if len(self.cache) > self.capacity:
            # Remove the least recently used node
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
