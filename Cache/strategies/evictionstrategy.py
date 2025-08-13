from abc import ABC, abstractmethod

from Cache.model.data import Key
from Cache.model.node import Node
from Cache.utils.responsedto import ResponseDto
from Cache.linkedlist.doublelikedlist import DoubleLinkedList


class Strategy(ABC):
    @abstractmethod
    def put(self, node: Node):
        pass

    @abstractmethod
    def get(self, key: Key):
        pass


class LRUCache(Strategy):
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dic = dict()
        self.linked_list = DoubleLinkedList()

    def get(self, key: Key):
        if key not in self.dic:
            return f"key {key.key} not found in the cache"
        store_node = self.dic.get(key, None)
        self.linked_list.remove_node(store_node)
        self.linked_list.add_node_front(store_node)
        return ResponseDto().success(store_node.key.key, store_node.value.value)

    def put(self, node: Node):
        if node.key in self.dic:
            existing_node = self.dic.get(node.key)
            self.linked_list.remove_node(existing_node)
            self.linked_list.add_node_front(existing_node)
            existing_node.value = node.value
            return ResponseDto().success(existing_node.key.key, existing_node.value.value)
        else:
            print(f"running put")
            if len(self.dic) >= self.capacity:
                end_node = self.linked_list.remove_from_end()
                del self.dic[end_node.key]
            self.linked_list.add_node_front(node)
            self.dic[node.key] = node
            response = ResponseDto().success(node.key.key, node.value.value)
            return response






