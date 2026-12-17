class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        from collections import deque
        adjlist=[[] for _ in range(n)]
        for u,v in edges:
            adjlist[u].append(v)
            adjlist[v].append(u)


        visited=[False]*n
        q=deque()
        q.append(source)
        visited[source]=True
        while q:
            node=q.popleft()
            if node==destination:
                return True

            for neig in adjlist[node]:
                if not visited[neig]:
                    q.append(neig)
                    visited[neig]=True

        return False                 
        