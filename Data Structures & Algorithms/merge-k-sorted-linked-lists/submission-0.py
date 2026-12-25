# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        while [] in lists:
            lists.remove([])
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]
        if len(lists) == 2:
            node1 = lists[0]
            node2 = lists[1]
            head = ListNode()
            buf = head
            while node1 is not None and node2 is not None:
                if node1.val < node2. val:
                    buf.next = node1
                    node1 = node1.next
                    buf = buf.next
                else:
                    buf.next = node2
                    node2 = node2.next
                    buf = buf.next
            while node1 is not None:
                buf.next = node1
                node1 = node1.next
                buf = buf.next
            while node2 is not None:
                buf.next = node2
                node2 = node2.next
                buf = buf.next

            return head.next
        n = len(lists)
        while n>1:
            step=0
            v = lists[n-1]
            
            for j in range(0, n-n%2, 2):
                lists[step] = self.mergeKLists(lists[j:j+2])
                step += 1
            if (n % 2) == 1:
                lists[step] = v
                step += 1
            n = step
            
            
        return lists[0]
        