# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # check if both are None
            # return True
        # else
            # return False
        
        # curr check
        # left check
        # right check

        # check if all
            # return true
        
        if not p and not q:
            return True
        elif (not p and q) or (not q and p):
            return False

        curr_check = (p.val == q.val)
        left_check = self.isSameTree(p.left,q.left)
        right_check = self.isSameTree(p.right,q.right)

        if curr_check and left_check and right_check:
            return True
        else:
            return False
