from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        m = len(grid)
        n = len(grid[0])

        q = deque()
        fresh = 0

        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        
        if fresh == 0:
            return 0

    
        directions = [(0,1), (0,-1), (1,0), (-1,0)]

        minutes = 0

        
        while q:

            size = len(q)
            rotten = False

            for _ in range(size):

                r, c = q.popleft()

                for dr, dc in directions:

                    nr = r + dr
                    nc = c + dc

                    if (0 <= nr < m and
                        0 <= nc < n and
                        grid[nr][nc] == 1):

                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))
                        rotten = True

            if rotten:
                minutes += 1


        if fresh > 0:
            return -1

        return minutes