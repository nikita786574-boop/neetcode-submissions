class Node:
    def __init__(self, key: int, value: int, next: Node = None, prev: Node = None ):
        self.key = key
        self.value = value
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.len = 0
        self.head = None
        self.dct = dict()
        self.last = None

    def get(self, key: int) -> int:
        if self.last:
            if self.last.key == key:
                return self.last.value
        if key in self.dct:
            to_del = self.dct[key]
            if to_del.prev:
                to_del.prev.next = to_del.next
            else:
                self.head = to_del.next
            if to_del.next:
                to_del.next.prev = to_del.prev
            self.last.next = to_del
            to_del.prev = self.last
            to_del.next = None
            self.last = to_del
            return self.dct[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if self.head is None:
            self.head = Node(key, value)
            self.len = 1
            self.dct[key] = self.head
            self.last = self.head
            return
        new_item = Node(key, value, None, self.last)
        if self.len == self.capacity and key not in self.dct:
            if not (self.len == 1):
                self.head.next.prev = None
            del self.dct[self.head.key]
            self.head = self.head.next
            self.len -= 1
        if key in self.dct:
            to_del = self.dct[key]
            if not (self.head.key == key):
                to_del.prev.next = to_del.next
            else:
                if self.len == 1:
                    self.head = new_item
                else:
                    self.head = to_del.next
            if not (self.last.key == key):
                to_del.next.prev = to_del.prev
            else:
                if self.len == 1:
                    self.last = new_item
                else:
                    self.last = to_del.prev
        else:
            self.len += 1
        if self.len == 1:
            self.head = new_item
            new_item.prev = None
        else:
            self.last.next = new_item
            new_item.prev = self.last
        self.dct[key] = new_item
        self.last = new_item
        

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)