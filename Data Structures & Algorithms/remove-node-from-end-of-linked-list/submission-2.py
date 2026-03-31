# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        fast = slow = head
        start = head
        halflen = 0
        curr = 0
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            halflen += 1
        if fast == None:
            length = halflen * 2
        else:
            length = (halflen * 2) + 1
        print(length)
        if length == 1:
            return None
        
        while curr < length-n-1:
            curr += 1 
            start = start.next
        if curr == length-n:
            return head.next
        temp = start.next.next
        start.next = temp
        return head