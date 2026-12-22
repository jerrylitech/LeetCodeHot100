from platform import node


class Node:
    def __init__(self, key:int, value:int) -> None:
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    """LRU (Least Recently Used) Cache implementation with O(1) get and put."""

    def __init__(self, capacity: int) -> None:
        # raise NotImplementedError("TODO: implement __init__")
        self.capacity = capacity
        self.cache = {} # k -> v
        self.head =Node(0,0)
        self.tail=Node(0,0)
        self.head.next=self.tail
        self.tail.next=self.head

    def remove(self,node) -> None: # remove specfic node
        prev=node.prev
        next=node.next
        prev.next=next
        next.prev=prev

    def insert(self,node) -> None: # insert node at the begining (after head)
        prev=self.head
        next=self.head.next
        prev.next=node
        node.prev=prev
        node.next=next
        next.prev=node

    def get(self, key: int) -> int:
        # raise NotImplementedError("TODO: implement get")
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        # raise NotImplementedError("TODO: implement put")
        if key in self.cache: # kill old node if key alreday exists
            old_node = self.cache[key]
            self.remove(old_node)
            del self.cache[key]
        new_node = Node(key,value)
        self.insert(new_node)
        self.cache[key]=new_node
        if len(self.cache)>self.capacity: # kill lru node if capacity exceeded
            lru_node=self.tail.prev
            self.remove(lru_node)
            del self.cache[lru_node.key]
