class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        time = 0
        fresh=0
        q = deque()
        mins = 0
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        # count rotten and fresh
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh+=1 #count fresh
                if grid[r][c] == 2:
                    q.append((r,c)) #append rotten to queue
                    
        #we cant use def bfs here because we want to track all rottens simultaneously 

        while q and fresh > 0:
            for i in range(len(q)):
                r,c = q.popleft()
                for dr,dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or grid[nr][nc] == 2 or grid[nr][nc] == 0:
                        continue
                    grid[nr][nc] = 2
                    fresh -=1
                    q.append((nr,nc))
            mins+=1 
        
        if fresh == 0:
            return mins
        
        return -1