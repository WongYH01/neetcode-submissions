class Solution:
    # Logic: permutate ALL numbers after it then add it infront or behind. Eg 1,2,3,4. find all permutations of 2,3,4 then add 1 in any gaps -> find all permutations of 3,4 then add 2 in any gaps -> ...

    def permute(self, nums: List[int]) -> List[List[int]]:
        # helper function taking in the current index and OG nums list
            # Base Case: when curr index >= length of nums
                # return empt list in list
            
            # recurse function to get curr perm list
            # empty list to hold res_perms
            # iterate thru each perm in perm list
                # iterate thru each index of perm +1 for the end
                    # create tmp copy
                    # use insert method to insert the elem at the index
                    # append to the empty list
            # return the list

        def helper(curr_idx, nums):
            if curr_idx >= len(nums):
                return [[]]
            
            curr_perm_arr = helper(curr_idx+1, nums)
            res_perm_arr = []

            for p in curr_perm_arr:
                for j in range(len(p)+1):
                    tmp = p.copy()
                    tmp.insert(j,nums[curr_idx])
                    res_perm_arr.append(tmp)
            
            return res_perm_arr
        
        return helper(0, nums)
        