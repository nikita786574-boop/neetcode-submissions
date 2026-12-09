# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        # Беру 0-й и последний.
        # ставлю последний после 0-го и делаю 1-й нулевым
        start = head
        if start is None or start.next is None or start.next.next is None:
            return
        fast = head
        slow = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next
            if fast is not None:
                fast = fast.next
        # Меняю направление
        del fast
        ptr1 = slow.next
        ptr2 = ptr1.next
        slow.next = None
        slow = None
        while True:
            ptr1.next = slow
            if ptr2 is None:
                break
            slow = ptr1
            ptr1 = ptr2
            ptr2 = ptr2.next
        last = ptr1
        while True:
            start, last = self.recursion(start, last)
            if start.next is None or last is None:
                break

        return
    @staticmethod
    def recursion(start, last):
        next_start = start.next
        next_last = last.next
        start.next = last
        last.next = next_start
        start = next_start
        last = next_last
        
        return start, last
        
        
        
        