#
# @lc app=leetcode id=2265 lang=python3
#
# [2265] Count Nodes Equal to Average of Subtree
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from lc_test import *
class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:

        def dfs(node: TreeNode):
            if node == None:
                return 0, 0, 0

            ls, lc, la = dfs(node.left)
            rs, rc, ra = dfs(node.right)

            s = ls + rs + node.val
            cnt = lc + rc + 1
            a = 1 if s//cnt == node.val else 0
            acnt = a + la + ra
            
            return s, cnt, acnt

        _, _, ans = dfs(root)

        return ans
# @lc code=end

null = None

if __name__ == "__main__":
    test(Solution(),
        (tree([4,8,5,0,1,null,6]), 5),
    )