"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # hashmap for nodes. old node as key, new node as val
        # pointer for head
        # another pointer for head

        # check if head is None
            # return none

        # iterate thru old pointer
            # create a new node with same val
            # add to hashmap
        
        # iterate thru 2nd old pointer
            # get the random node
            # get the new node using curr old node as key

            # set the .next of new node as the val using old node.next as key
            # set the .random of new node
        
        # return the val of map with head as key

        node_map = {}
        
        head_ptr1 = head
        head_ptr2 = head

        if not head:
            return None

        while head_ptr1:
            new_node = Node(head_ptr1.val)
            node_map[head_ptr1] = new_node

            head_ptr1 = head_ptr1.next

        while head_ptr2:
            old_rand = head_ptr2.random
            
            curr_new_node = node_map[head_ptr2]

            if not head_ptr2.next:
                curr_new_node.next = None
            else:
                curr_new_node.next = node_map[head_ptr2.next]

            if not old_rand:
                curr_new_node.random = None
            else:
                curr_new_node.random = node_map[old_rand]
            
            head_ptr2 = head_ptr2.next
        
        return node_map[head]

