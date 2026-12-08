#
# @lc app=leetcode id=332 lang=python3
#
# [332] Reconstruct Itinerary
#

from lc_test import *

# @lc code=start
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        for from_, to in tickets:
            heapq.heappush(graph[from_], to)
            
        stack = []        

        def dfs(u):
            while graph[u]:
                v = heapq.heappop(graph[u])
                dfs(v)
                    
            stack.append(u)            

        dfs("JFK")
        
        return stack[::-1]

            


# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ([["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]], ["JFK","MUC","LHR","SFO","SJC"]),
        ([["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]], ["JFK","ATL","JFK","SFO","ATL","SFO"]),

    )
