"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None
        new_head = Node(head.val)
        if head == head.random:
            new_head.random = new_head
        
        
        index = 1
        new_buffer = new_head
        buffer = head
        head.index = 0
        dct = dict({0: new_head})
        while buffer.next != None:
            buffer = buffer.next
            new_buffer.next = Node(buffer.val)
            buffer.index = index
            dct[index] = new_buffer.next
            new_buffer = dct[index]
            index += 1
        buffer = head
        new_buffer = new_head
        while buffer != None:
            
            if buffer.random is not None:
                new_buffer.random = dct[buffer.random.index]
            buffer = buffer.next
            new_buffer = new_buffer.next
        return new_head