class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # helper function taking params: curr arr, res arr, count hashmap, nums
            # Base Case: curr arr is of length of nums
                # append deep copy of curr arr to res arr
                # return
            
            # iterate thru the keys in hashmap
                # check if count is 0 (if all copies have been used alrdy)
                    # continue the loop
                
                # count -1 of num
                # append num to curr list
                # recurse the function
                # count +1 back of num
                # pop out curr list
            
            # return res
        
        def helper(curr_list, res_list, count_map, nums):
            if len(curr_list) == len(nums):
                res_list.append(curr_list.copy())
            
            for num in count_map:
                if not count_map[num]:
                    continue
                
                count_map[num] -= 1
                curr_list.append(num)

                helper(curr_list,res_list,count_map,nums)
             
                count_map[num] += 1
                curr_list.pop()
            
            return res_list
        
        return helper([],[],Counter(nums),nums)

        
