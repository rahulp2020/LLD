class Node:
    def __init__(self, key, value, next_node = None, prev = None):
        self.key = key
        self.value = value
        self.next = next_node
        self.prev = prev