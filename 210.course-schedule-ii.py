#
# @lc app=leetcode id=210 lang=python3
#
# [210] Course Schedule II
#

from lc_test import *

# @lc code=start
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        indegree = [0] * numCourses
        afterClass = defaultdict(list)
        for a, b in prerequisites:
            indegree[a] += 1
            afterClass[b].append(a)

        que = deque([i for i, d in enumerate(indegree) if d == 0])
        
        print(indegree, afterClass, que)

        ans = []
        while que:
            b = que.popleft()
            ans.append(b)

            for a in afterClass[b]:                
                indegree[a] -= 1
                if indegree[a] == 0:
                    que.append(a)

        if len(ans) != numCourses:
            return []

        return ans







        


        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('numCourses = 2, prerequisites = [[1,0]]', [0,1]),
        ('numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]', [0,2,1,3]),
        # ('numCourses = 1, prerequisites = []', [0]),
    )