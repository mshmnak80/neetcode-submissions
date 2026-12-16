class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        #the original color we want to check and replace
        # i.e original 1 and replace it with color 2
        orig = image[sr][sc]
        # check orig color is already set return do not execut
        if orig ==color:
            return image

        m = len(image)
        n =len(image[0])

        def dfs(r,c):
            #if r and c are oout of bound 
            # if the color is different of the one we want to fill
            # lets say we want to replace 1 by 2 but we encountared 0 
            if r < 0 or r >=m or c < 0 or c >=n or image[r][c] != orig:
                return 

            image[r][c] = color
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        dfs(sr,sc)
        return image 
