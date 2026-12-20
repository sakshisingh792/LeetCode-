
from collections import deque

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:

        n = len(edges)
        adj = [[] for _ in range(n + 1)]

        for u, v in edges:

            # Check if v is already reachable from u
            visited = [0] * (n + 1)
            q = deque([u])
            visited[u] = 1

            while q:
                node = q.popleft()

                if node == v:
                    return [u, v]

                for neighbour in adj[node]:
                    if visited[neighbour] == 0:
                        visited[neighbour] = 1
                        q.append(neighbour)

            # No existing path, so add this edge
            adj[u].append(v)
            adj[v].append(u)

        return []
