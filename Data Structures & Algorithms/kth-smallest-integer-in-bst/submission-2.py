# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # init stack
        
        # while the root still exists
            # push that into stack
            # move to .left

        
        # counter
        # while the stack exists
            # pop the node
            # up counter
            # check if counter is k
                # return the val
            
            # if root has a .right
                # pointer at .right
                # while pointer exists
                    # push into stack
                    # move to .left
        node_stk = []

        while root:
            node_stk.append(root)
            root = root.left
        
        rank = 0
        while node_stk:
            popped = node_stk.pop()
            rank += 1
            if rank == k:
                return popped.val
            
            if popped.right:
                pop_ptr = popped.right
                while pop_ptr:
                    node_stk.append(pop_ptr)
                    pop_ptr = pop_ptr.left
        





            