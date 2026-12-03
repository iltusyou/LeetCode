#
# @lc app=leetcode id=136 lang=python3
#
# [136] Single Number
#

# @lc code=start
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        dic = {}
        for num in nums:
            if num not in dic:
                dic[num] = 1
            else:
                dic.pop(num, None)

        return list(dic.keys())[0]
# @lc code=end


nums = [4,1,2,1,2]

sol = Solution()
ans = sol.singleNumber(nums)
print(ans)