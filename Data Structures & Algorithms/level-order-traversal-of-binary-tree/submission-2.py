# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # res array

        # push root into queue

        # while queue not empty
            # tmp array
            # iterate thru the queue with i
                # pop out from left
                # append to tmp
                
                # check if have left
                    # add
                # check if have right
                    # add
            # append tmp to res array
        
        res_arr = []
        queue = deque()

        if not root:
            return res_arr
        else:
            queue.append(root)
        
        while queue:
            tmp_arr = []
            for i in range(len(queue)):
                tmp = queue.popleft()
                tmp_arr.append(tmp.val)

                if tmp.left:
                    queue.append(tmp.left)
                
                if tmp.right:
                    queue.append(tmp.right)
            res_arr.append(tmp_arr)
        
        return res_arr

