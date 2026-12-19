class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # helper function taking the index, nums, curr list and res list
            # Base Case: index reaches end of nums
                # append deep copy of current list to res list
                # return back
            
            # append the curr number to curr list
            # recurse the function incrementing the index and updated curr list

            # pop out the curr list
            # recurse the function incrementing the index and updated curr list

        def helper(idx, nums, curr_list, res_list):
            if idx == len(nums):
                res_list.append(curr_list.copy())
                return
            
            curr_list.append(nums[idx])
            helper(idx+1, nums, curr_list, res_list)

            curr_list.pop() 
            helper(idx+1, nums, curr_list, res_list)

            return res_list
        
        return helper(0,nums,[],[]) 