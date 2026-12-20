class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # helper function taking params(idx, curr_list, nums, target): 
            # Base Case 1: Check if sum of nums arr same as target
                # append deep copy
                # return 
            # Base Case 2: Check if sum exceed target or idx exceeds len of nums
                # return
            

            # iterate from curr idx to len of nums
                # get the remainder between target and elem at curr_idx
                # if remainder smaller than 
        def helper(idx, curr_list, res_list, nums, target, curr_sum):
            if curr_sum == target:
                res_list.append(curr_list.copy())
                return
            if curr_sum > target or idx >= len(nums):
                return
            

            for j in range(idx, len(nums)):
                curr_list.append(nums[j])
                helper(j,curr_list, res_list, nums, target, curr_sum+nums[j])
                curr_list.pop()
            
            return res_list
        
        return helper(0, [], [],nums, target, 0)