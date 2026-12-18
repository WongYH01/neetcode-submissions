class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # helper function taking params: curr index, curr sum, curr list, res list, candidate, target
            # Base Case 1: check if curr sum same as target
                # append a deep copy to res list
                # return
            # Base Case 2: curr index exceeds len of candidates or curr sum exceeds target
                # return
            

            # iterate from curr index + 1 to the end
                # check if its not the starting index and the previous elem != curr elem
                    # skip this loop
                # Case 1: appending the value
                # recursing the function
                # Case 2: pop it out
        # sort the candidates and place in helper function
        def helper(idx, curr_sum, curr_list, res_list, candidates, target):
            if curr_sum == target:
                res_list.append(curr_list.copy())
                return
            if idx >= len(candidates) or curr_sum > target:
                return
            
            for j in range(idx, len(candidates)):
                if j != idx and candidates[j] == candidates[j-1]:
                    continue
                curr_list.append(candidates[j])
                helper(j+1, curr_sum+candidates[j], curr_list, res_list, candidates, target)
                
                curr_list.pop()
            
            return res_list
        
        candidates.sort()
        return helper(0,0,[],[],candidates,target)