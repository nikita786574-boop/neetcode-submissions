# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = nex   t
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        n = 0
        current = head
        if k == 1:
            return head

        while current is not None:
            n += 1
            current = current.next

        limit = n - n % k
        first = True
        buffer = head.next
        last = head
        dop_buff = head
        index = 1
        while index < limit:
            index += 1
            buffer.next, buffer, last = last, buffer.next, buffer
            if index % k == 0:
                if first:
                    head = last
                    first = False
                    
                else:
                    prev_tail.next = last 
                if buffer is None:
                    dop_buff.next = buffer
                    break
                dop_buff.next = buffer
                prev_tail = dop_buff
                dop_buff = buffer
                buffer, last = buffer.next, buffer
                index += 1
        return head