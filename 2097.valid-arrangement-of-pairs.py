#
# @lc app=leetcode id=2097 lang=python3
#
# [2097] Valid Arrangement of Pairs
#

from lc_test import *

# @lc code=start
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        dic = defaultdict(int)
        graph = defaultdict(list)

        for start, end in pairs:
            dic[start] -= 1
            dic[end] += 1

            graph[start].append(end)

        ps = sorted([(v, k) for k, v in dic.items() if v != 0])

        if ps:
            start = ps[0][1]
            end = ps[1][1]
        else:
            start, end = pairs[0]

        ans = []
        def dfs(u, prev):
            while graph[u]:
                v = graph[u].pop()
                dfs(v, u)
            ans.append([prev, u])

        dfs(start, -1)
        ans.pop()
                    
        return ans[::-1]
    
    def validArrangement_stack(self, pairs: list[list[int]]) -> list[list[int]]:
        dic = defaultdict(int)
        graph = defaultdict(list)

        for start, end in pairs:
            dic[start] -= 1
            dic[end] += 1

            graph[start].append(end)

       
        ps = sorted([(v, k) for k, v in dic.items() if v != 0])

        if ps:
            start = ps[0][1]
            end = ps[1][1]
        else:
            start, end = pairs[0]
        
        stack = [start]
        a = []

        while stack:
            if graph[stack[-1]]:
                next_ = graph[stack[-1]].pop()
                stack.append(next_)
            else:
                a.append(stack.pop())         
            
        ans = []
        for i in range(len(a)-1, 0, -1):
            ans.append([a[i], a[i-1]])
   
        return ans
        
# @lc code=end

pairs = [[i, i+1] for i in range(10)]

if __name__ == "__main__":
    test(Solution().validArrangement_stack,
    # ("pairs = [[5,1],[4,5],[11,9],[9,4]]", [[11,9],[9,4],[4,5],[5,1]]),    
    # ("pairs = [[1,3],[3,2],[2,1]]", [[1,3],[3,2],[2,1]]),    
    # ("pairs = [[1,2],[1,3],[2,1]]", [[1,2],[2,1],[1,3]]),    
    ("pairs = [[1,2],[1,3],[3,1]]", [[1,3],[3,1],[1,2]]),    
    # (pairs, []),    
)