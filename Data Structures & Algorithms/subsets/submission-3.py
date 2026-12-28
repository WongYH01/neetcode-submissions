class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        def helper(curr_idx, curr_list, res_list, nums):
            if curr_idx >= len(nums):
                res_list.append(curr_list.copy())
                return

            curr_list.append(nums[curr_idx])
            helper(curr_idx+1, curr_list, res_list, nums)

            curr_list.pop()
            helper(curr_idx+1, curr_list, res_list, nums)

            return res_list 
        
        return helper(0,[],[],nums)