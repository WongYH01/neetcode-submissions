class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # helper function taking in params: row idx, col idx, curr_word, visited set, board, word
            # Base Case 1: if the curr word is not the prefix of word
                # return false
            # Base Case 2: len of curr_word same as word
                # return curr_word == word

            
            # have a list of base directions for adjacent
            # iterate thru the base directions
                # update the row idx
                # update the col idx

                # recurse with updated indexes
                # check if res is true
                    # return true
                # slice word
            # return false
        
        # iterate row with i
            # iterate col with j
                # create visited set with the curr i and j
                # run the helper function see if true
                    # true
            # false
        
        def helper(row_idx, col_idx, curr_word, visited, board, word):
            if not word.startswith(curr_word):
                return False
            if len(curr_word) == len(word):
                return curr_word == word
            

            base_direction = [(-1,0),(0,-1),(0,1), (1,0)]
            for row_change, col_change in base_direction:
                new_row_idx = row_idx + row_change
                new_col_idx = col_idx + col_change

                if (len(board) > new_row_idx >= 0 and len(board[0]) > new_col_idx >= 0 and ((new_row_idx,new_col_idx) not in visited)):
                    curr_word += board[new_row_idx][new_col_idx]
                    visited.add((new_row_idx,new_col_idx))
                
                    if helper(new_row_idx,new_col_idx,curr_word, visited, board, word):
                        return True


                    curr_word = curr_word[:-1]
                    visited.remove((new_row_idx,new_col_idx))
            
            return False
        

        for i in range(len(board)):
            for j in range(len(board[0])):
                curr_word = board[i][j]
                visited = {(i, j)}

                if helper(i, j, curr_word, visited, board, word):
                    return True

        return False