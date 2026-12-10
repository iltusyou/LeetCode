#
# @lc app=leetcode id=1203 lang=python3
#
# [1203] Sort Items by Groups Respecting Dependencies
#

from lc_test import *

# @lc code=start
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        indegree = [0] * n
        after = defaultdict(list)

        indegreeGroup = [0] * m
        groupDic = defaultdict(set)        
        beforeGroups = defaultdict(set)  
        afterGroups = defaultdict(set)        

        for i, items in enumerate(beforeItems):
            indegree[i] = len(items)
            groupDic[group[i]].add(i)
            
            for b in items:                
                after[b].append(i)
                
                if group[i] != group[b]:
                    beforeGroups[group[i]].add(b)                              
                    afterGroups[b].add(group[i])


        print(groupDic)


            

        for i in range(m):
            indegreeGroup[i] = len(beforeGroups[i])

        print(indegree, after)
        print('group', beforeGroups, afterGroups, groupDic, indegreeGroup)
       

        queGroup = deque()
        for i, d in enumerate(indegreeGroup):
            if d == 0:
                queGroup.append(i)

        print('queGroup', queGroup)

        ans = []

        def sortItems(currGroup: int):
            if currGroup == 1:
                ...

            que = deque()

            for i in groupDic[currGroup].copy():
                if indegree[i] == 0:
                    que.append(i)
                    groupDic[currGroup].remove(i)            

            while que:
                b = que.popleft()
                ans.append(b)

                for a in after[b]:
                    indegree[a] -= 1

                    if indegree[a] == 0 and group[a] == currGroup:
                        que.append(a)
                        groupDic[currGroup].remove(a)

                    if group[a] != -1:
                        indegreeGroup[group[a]] -= 1

                        if indegreeGroup[group[a]] == 0:
                            queGroup.append(group[a])

            print('done', currGroup, indegree, indegreeGroup)
                        
        sortItems(-1)
        while queGroup:
            g = queGroup.popleft()
            sortItems(g)
            sortItems(-1)
       
        sortItems(-1)

        print(ans)

        if len(ans) != n:
            return []




        return ans

     




        

# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]', [6,3,4,1,5,2,0,7]),
        # ('n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]', []),
        # ('n = 5, m = 5, group = [2,0,-1,3,0], beforeItems = [[2,1,3],[2,4],[],[],[]]', [3,2,4,1,0]),
        # ('n = 5, m = 3, group = [0,0,2,1,0], beforeItems = [[3],[],[],[],[1,3,2]]', [3,2,0,1,4]),
        # ('n = 3, m = 2, group = [0,-1,1], beforeItems = [[1],[2],[]]', [2,1,0]),
        # ('n = 4, m = 3, group = [0,1,-1,-1], beforeItems = [[2],[0,3],[3],[]]', [3,2,0,1]),
        ('n = 4, m = 2, group = [-1,1,1,0], beforeItems = [[],[0],[0,1,3],[0]]', [0,3,1,2]),
     
    )