# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists: return None

        while len(lists) > 1:
            mergedLists = []
            i = 0
            while i+1 < len(lists):
                mergedLists.append(self.mergeTwoLists(lists[i], lists[i + 1]))
                i += 2
            if i + 1== len(lists):
                mergedLists.append(lists[i])
            lists = mergedLists

        return lists[0]
    

    def mergeTwoLists(self, list1, list2):
        dummy = head = ListNode()

        while list1 and list2:
            if list1.val > list2.val:
                list1, list2 = list2, list1
            dummy.next = list1
            list1 = list1.next
            dummy = dummy.next
        if list1 or list2:
            dummy.next = list1 or list2
        return head.next