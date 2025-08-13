from Cache.model.node import Node


class DoubleLinkedList:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def add_node_front(self, node: Node):
        try:
            node.next = self.head.next
            node.prev = self.head
            self.head.next.prev = node
            self.head.next = node
        except Exception as e:
            print(f"exception accur while adding value to the front")
            pass

    def remove_node(self, node: Node):
        node.next.prev = node.prev
        node.prev.next = node.next

    def remove_from_end(self):
        if self.tail.prev == self.head:
            return None
        node_to_remove = self.tail.prev
        self.remove_node(node_to_remove)
        return node_to_remove
