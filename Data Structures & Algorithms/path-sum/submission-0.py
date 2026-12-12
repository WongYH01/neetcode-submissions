# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        # Base Case: if its not a node 
            # return false
        
        # check if targetSum - curr val is 0
            # return True
        # get the left sum recursing left, updating targetSum to be remainder
        # check if the curr val + 

        if not root:
            return False
        
        remainder = targetSum - root.val
        if not root.left and not root.right and remainder == 0:
            return True
        
        if self.hasPathSum(root.left, remainder):
            return True
        if self.hasPathSum(root.right, remainder):
            return True
        
        return False