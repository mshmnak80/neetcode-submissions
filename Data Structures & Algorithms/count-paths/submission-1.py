class Solution:
    # use 2 dp 
    #def uniquePaths(self, rows: int, cols: int) -> int:
    #     prevRow = [0]*cols
        
    #     for r in range(rows-1,-1,-1):
    #         curRow = [0]*cols
    #         curRow[cols-1] = 1
        
    #         for c in range (cols-2,-1,-1):
    #             curRow[c] = curRow[c+1] + prevRow[c]
    #         prevRow = curRow
        
    #     return prevRow[0]
    
    #use 1 dp
    def uniquePaths(self, rows: int, cols: int) -> int:

        row = [1]*cols

        #for r in range(rows-1)
        #bottom row allready init with 1's
        for r in range(rows-2,-1,-1):
            for c in range(cols-2,-1,-1):
                row[c] = row[c] + row[c+1]
        
        return row[0]

