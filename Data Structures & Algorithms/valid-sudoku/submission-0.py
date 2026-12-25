class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        default = {"1":0, "2":0, "3":0, "4":0, "5":0, "6":0, "7":0, "8":0, "9":0}
        
        cols = [default.copy() for _ in range(9)]

        box1 = default.copy()
        box2 = default.copy()
        box3 = default.copy()
        for r, row in enumerate(board):
            if r%3 == 0:
                box1 = default.copy()
                box2 = default.copy()
                box3 = default.copy()
            
            row_check = default.copy()
            for c, col in enumerate(row):

                if col == ".":
                    continue
                row_check[col] += 1

                if row_check[col] > 1:
                    return False
                
                    
                
                cols[c][col] += 1
                if cols[c][col] > 1:
                    return False  
                
                if 0 <= c < 3:
                    box1[col] += 1

                    if box1[col] > 1:
                        return False
                    
                if 3 <= c < 6:
                    box2[col] += 1

                    if box2[col] > 1:
                        return False

                if 6 <= c < 9:
                    box3[col] += 1 

                    if box3[col] > 1:
                        return False
        
        return True