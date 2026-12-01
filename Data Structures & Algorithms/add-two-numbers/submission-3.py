# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # l1 pointer
        # l2 pointer
        # carry over as 0
        # prev node as empty node

        # check if l1 or l2 or carry over
            # tmp as 0
            # add tmp to carry over

            # check if l1 exists
                # add l1.val to tmp

            # check if l2 exists
                # add l2.val to tmp
            
            # set carry over to be tmp//10
            # set tmp to %= 10

            # selected_node
            # check if l1 still exists
                # set selected_node to l1
            # elif l2 exists
                # set selected_node to l2
            # else
                # create a new node
            
            # point prev_node.next to selected_node

            # check if l1 exists
                # move next
            
            # check if l2 exists
                # move next
        l1_ptr = l1
        l2_ptr = l2

        carry_over = 0
        prev_node = ListNode()

        while l1_ptr or l2_ptr or carry_over:
            tmp = 0
            tmp += carry_over

            if l1_ptr:
                tmp += l1_ptr.val
            
            if l2_ptr:
                tmp += l2_ptr.val
            
            carry_over = tmp // 10
            tmp %= 10

            selected_node = None

            if l1_ptr:
                selected_node = l1_ptr
            elif l2_ptr:
                selected_node = l2_ptr
            else:
                selected_node = ListNode()
            
            selected_node.val = tmp
            prev_node.next = selected_node
            prev_node = prev_node.next

            if l1_ptr:
                l1_ptr = l1_ptr.next

            if l2_ptr:
                l2_ptr = l2_ptr.next

        return l1





