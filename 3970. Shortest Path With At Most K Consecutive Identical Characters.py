from collections import defaultdict
import heapq
from typing import List


class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:

        graph = [[] for _ in range(n)]
        for e in edges:
            u, v, w = e        
            graph[u].append((w, v))

        dist = [[float('inf')]*(k+1) for _ in range(n)]
        dist[0][1] = 0

        h = [(0, 1, 0)]

        heapq.heapify(h)

        while h:
            print(h, dist)
            weight, cnt, curr = heapq.heappop(h)

            if weight > dist[curr][cnt]:
                continue

            if curr == n-1:
                return weight    
                
            for w, v in graph[curr]:  
                next_cnt = 1 if labels[v] != labels[curr] else cnt + 1
                next_weight = weight + w

                if next_cnt <= k and next_weight < dist[v][next_cnt]:
                    dist[v][next_cnt] = next_weight
                    heapq.heappush(h, (next_weight, next_cnt, v))
         
        return -1
    
n = 3
edges = [[0,1,1],[1,2,1],[0,2,3]]
labels = "aab"
k = 2

# n = 3
# edges = [[0,1,1],[1,2,1]]
# labels = "aaa"
# k = 2

# n = 3
# edges = [[0,1,1802],[1,0,4223],[2,0,1537]]
# labels = "gki"
# k = 1

sol = Solution()
ans = sol.shortestPath(n, edges, labels, k)
print(ans)


