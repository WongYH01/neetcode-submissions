# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # res node as empty Node class
        # pointer to res node

        # var to carry extra
        # check if l1 or l2 or extra still exists
            # set tmp as extra first
            
            # check if l1 exists
                # add val of l1
                # move l1 to the next

            # check if l2 exists
                # add val of l2
                # move l2 to the next

            # check if tmp > 9
                # set tmp to the mod of 10 itself
                # set carry to 1
            
            # move res node
        
        res_node = ListNode()
        res_ptr = res_node

        extra = 0
        while l1 or l2 or extra:
            tmp = extra
            extra = 0

            if l1:
                tmp += l1.val
                l1 = l1.next
            
            if l2:
                tmp += l2.val
                l2 = l2.next

            if tmp > 9:
                tmp %= 10
                extra = 1
            
            tmp_node = ListNode(tmp)
            res_ptr.next = tmp_node
            res_ptr = res_ptr.next
        
        return res_node.next