# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # fast pointer
        # slow pointer

        # check if got no next (only 1 node)
            # True
        
        # while the slow pointer still exists
            # move slow by 1
            # move fast by 2

            # if slow and fast the same
                # True
        
        # return False

        fast, slow = head,head
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        
        return False