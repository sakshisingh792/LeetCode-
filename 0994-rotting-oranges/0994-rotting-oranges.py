
from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        col = len(grid[0])

        fresh_count = 0
        q = deque()

        for r in range(rows):
            for c in range(col):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh_count += 1

        minutes = 0

        while len(q) != 0 and fresh_count > 0:
            rotten = len(q)

            for _ in range(rotten):
                i, j = q.popleft()

                for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
                    new_i, new_j = i + dx, j + dy

                    if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= col:
                        continue

                    if grid[new_i][new_j] != 1:
                        continue

                    grid[new_i][new_j] = 2
                    fresh_count -= 1
                    q.append((new_i, new_j))

            minutes += 1

        if fresh_count > 0:
            return -1
        else:
            return minutes
