class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # helper function taking in params: curr_str, hashmap of counts, res_list, n
            # Base Case 1: len of curr_str meets n*2
                # append deep copy of curr_str to res_list
                # return
            # Base Case 2: val of closing is smaller than val of opening
                # return
            
            # check if opening have
                # concat opening
                # take out the count in count map
                # recurse function
                # slice string
                # put count in

            # check if closing have
                # concat closing
                # take out the count in count map
                # recurse function
                # slice string
                # put count in
            
            # return res_list
        
        def helper(curr_str, count_map, res_list, n):
            
            if count_map[")"] < count_map["("]:
                return
            if len(curr_str) == n*2:
                res_list.append(curr_str)
                return
            
            if count_map["("]:
                curr_str += "("
                count_map["("] -= 1
                
                helper(curr_str,count_map, res_list, n)

                curr_str = curr_str[:-1]
                count_map["("] += 1
            
            if count_map[")"]:
                curr_str += ")"
                count_map[")"] -= 1
                
                helper(curr_str,count_map, res_list, n)

                curr_str = curr_str[:-1]
                count_map[")"] += 1
            
            return res_list
        
        count_map = {"(":n,")":n}
        return helper("",count_map,[],n)

                
