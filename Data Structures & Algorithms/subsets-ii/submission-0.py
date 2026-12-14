class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # helper function taking params: index, nums, curr list, res list
            # Base Case: if index has reached out of bounds
                # append deep copy of curr list to res list
            
            # append elem at idx to curr list
            # recurse the function incrementing idx and curr list

            # pop the elem
            # while idx does not exceed length and idx elem is the same as the next idx elem
                # increment idx
            # recurse the function incrementing idx and curr list
        
        def helper(idx, nums, curr_list, res_list):
            if idx == len(nums):
                res_list.append(curr_list.copy())
                return
            
            curr_list.append(nums[idx])
            helper(idx+1, nums, curr_list, res_list)

            curr_list.pop()
            while idx+1 < len(nums) and nums[idx] == nums[idx+1]:
                idx += 1
            helper(idx+1, nums, curr_list, res_list)

            return res_list
        
        nums.sort()

        return helper(0,nums,[],[])