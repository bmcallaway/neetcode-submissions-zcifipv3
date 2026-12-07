# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        

        def reverse(head):
            prev = None
            while head:
                next = head.next
                head.next = prev
                prev = head
                head = next
            return prev
        
        slow, fast = head, head.next

        while slow and fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        l1, l2 = head, slow.next
        slow.next = None

        l2 = reverse(l2)
        
        while l2:
            l1n = l1.next
            l2n = l2.next
            l1.next = l2
            l2.next = l1n
            l1 = l1n
            l2 = l2n




    