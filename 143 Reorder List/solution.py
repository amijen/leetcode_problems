# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next : return 
        # step 1 : find the middle 
        slow = fast = head 
        while fast.next and fast.next.next : 
            slow = slow.next 
            fast = fast.next.next

        # step 2 : reverse the second half 
        second = slow.next
        slow.next = None
        prev = None 
        while second : 
            next_node = second.next 
            second.next = prev 
            prev = second 
            second = next_node
        second = prev
        # step 3 : merge the two halves
        first = head 
        while second : 
            next_first = first.next
            next_second = second.next
            first.next = second 
            second.next = next_first 
            first = next_first
            second = next_second 