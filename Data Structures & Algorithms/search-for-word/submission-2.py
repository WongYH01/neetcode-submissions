class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # helper function taking in params: row_idx, col_idx, visited set, curr_word, board, word
            # Base Case 1: curr_word is not a prefix of word
                # false
            # Base Case 2: len of curr_word same as len of word
                # return curr_word == word
            
            # list of adjacent coords
            # iterate thru list
                # update the row and col idx
                # check if row and col idx in range and does not exist in visited set
                    # add coords to visited set
                    # concat to curr word
                    # check if recurse
                        # return True
                    # slice back
                    # remove coords from visited
            # return False
        def helper(row_idx, col_idx, visited, curr_word, board, word):
            if not word.startswith(curr_word):
                return False
            if len(word) == len(curr_word):
                return word == curr_word
            
            adj_coords = [(-1,0),(0,-1),(0,1),(1,0)]

            for r_chg, c_chg in adj_coords:
                new_r_idx, new_c_idx = row_idx + r_chg, col_idx + c_chg
                
                if (len(board) > new_r_idx >= 0) and (len(board[0]) > new_c_idx >= 0) and (new_r_idx,new_c_idx) not in visited:
                    visited.add((new_r_idx,new_c_idx))
                    curr_word += board[new_r_idx][new_c_idx]

                    if helper(new_r_idx, new_c_idx, visited, curr_word, board, word):
                        return True
                    
                    visited.remove((new_r_idx,new_c_idx))
                    curr_word = curr_word[:-1]
            
            return False
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                visited = {(i,j)}
                if helper(i, j, visited, board[i][j], board, word):
                    return True
        return False


