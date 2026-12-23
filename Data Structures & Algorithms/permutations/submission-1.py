class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # initial perm arr of [[]]

        # iterate thru nums
            # empty arr
            # iterate thru perm arr
                # iterate the indexes of perm +1
                    # tmp deep copy
                    # insert
                    # append to arr
            # replace perm arr
        # return perm arr

        res_perm_arr = [[]]

        for num in nums:
            new_arr = []
            for perm in res_perm_arr:
                for j in range(len(perm)+1):
                    tmp = perm.copy()
                    tmp.insert(j,num)
                    new_arr.append(tmp)
            res_perm_arr = new_arr

        return res_perm_arr 