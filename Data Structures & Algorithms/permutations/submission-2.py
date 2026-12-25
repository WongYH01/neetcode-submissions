class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # helper function taking params: curr idx, curr list, res list, used list, nums
            # Base Case: length of curr list same as len of nums
                # append deep copy of curr list to res list
                # return
            
            # iterate from curr_idx to nums
                # check if the used[curr_idx] false
                    # continue
                
                # change to true
                # append to curr list
                # recurse function
                # change back to false
                # pop from curr list
            
            # return res list
        
        def helper(curr_idx, curr_list, res_list, used_list, nums):
            if len(curr_list) == len(nums):
                res_list.append(curr_list.copy())
            
            for i in range(curr_idx, len(nums)):
                if used_list[i]:
                    continue
                
                used_list[i] = True
                curr_list.append(nums[i])

                helper(curr_idx, curr_list, res_list, used_list, nums)

                used_list[i] = False
                curr_list.pop()
            
            return res_list
        
        return helper(0,[],[],[False]*len(nums),nums)
                