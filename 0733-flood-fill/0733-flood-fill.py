
from collections import deque
from copy import deepcopy

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        r = len(image)
        c = len(image[0])

        visi = deepcopy(image)
        initial = image[sr][sc]

        if image[sr][sc] == color:
            return image

        q = deque()
        q.append((sr, sc))
        visi[sr][sc] = color

        while q:
            i, j = q.popleft()

            for x, y in [(0,1), (0,-1), (1,0), (-1,0)]:
                new_i = i + x
                new_j = j + y

                if new_i < 0 or new_i >= r or new_j < 0 or new_j >= c:
                    continue

                if visi[new_i][new_j] != initial:
                    continue

                visi[new_i][new_j] = color
                q.append((new_i, new_j))

        return visi
