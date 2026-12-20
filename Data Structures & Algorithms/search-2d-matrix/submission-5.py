class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        col = len(matrix[0])

        # find row
        top = 0
        bot = rows -1
        while top <= bot:
            row = (bot + top) // 2
            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]:
                bot = row - 1
            else:
                break
         # No row can contain target
        if top > bot:
            return False

        

        # find target inside row
        l = 0 
        r = len(matrix[row])-1

        while l <= r:
            m = (r + l) // 2

            if target > matrix[row][m]:
                l = m +1
            elif target < matrix[row][m]:
                r = m - 1
            else:
                return True
        return False

        