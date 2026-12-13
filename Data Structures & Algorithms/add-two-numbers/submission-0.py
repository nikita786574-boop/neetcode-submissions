# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        r = 0
        new_node = ListNode((l1.val + l2.val + r) % 10)
        r = (l1.val + l2.val + r) // 10
        l1 = l1.next
        l2 = l2.next
        buffer = new_node
        while l1 is not None or l2 is not None:
            if l1 and l2:
                new_node.next = ListNode((l1.val + l2.val + r) % 10)
                r = (l1.val + l2.val + r) // 10
                l1 = l1.next
                l2 = l2.next
                
            elif l1:
                new_node.next = ListNode((l1.val+ r) % 10)
                r = (l1.val + r) // 10
                l1 = l1.next
            else:
                new_node.next = ListNode((l2.val + r) % 10)
                r = (l2.val + r) // 10
                l2 = l2.next
            new_node = new_node.next
        if r != 0:
            new_node.next = ListNode(r)
        return buffer

