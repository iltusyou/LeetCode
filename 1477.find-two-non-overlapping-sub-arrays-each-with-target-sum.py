#
# @lc app=leetcode id=1477 lang=python3
#
# [1477] Find Two Non-overlapping Sub-arrays Each With Target Sum
#


from lc_test import *
# @lc code=start
class Solution:
    def minSumOfLengths(self, arr: list[int], target: int) -> int:
        n = len(arr)

        prefix_sum = [0]
        prefix_sum_dic = {
            0: -1
        }
        prefix_min = float('inf')
        prefix = [prefix_min] * (n+1)

        for i, a in enumerate(arr):
            curr = prefix_sum[-1] + a
            prefix_sum.append(curr)

            if curr - target in prefix_sum_dic:
                prefix_min = min(prefix_min, i - (prefix_sum_dic[curr - target]))

            prefix[i+1] = prefix_min
            prefix_sum_dic[curr] = i        
            

        suffix_sum = [0] * (n+1)
        suffix_sum_dic = {0: n}
        suffix_min = float('inf')
        suffix = [suffix_min] * (n+1)

        for i in range(n-1, -1, -1):
            curr = arr[i] + suffix_sum[i+1]
            suffix_sum[i] = curr

            suffix[i+1] = suffix_min

            if curr - target in suffix_sum_dic:
                suffix_min = min(suffix_min, (suffix_sum_dic[curr - target] - i))

            suffix[i] = suffix_min

            suffix_sum_dic[curr] = i

        ans = float('inf')

        for a, b in zip(prefix, suffix):
            ans = min(ans, a + b)

        return -1 if ans == float('inf') else ans

    # 滑動視窗 全部正數可使用
    # 負數要用prefix
    def minSumOfLengthsWindow(self, arr: list[int], target: int) -> int:        
        n = len(arr)
        s = 0

        best = [float('inf')]
        ans = float('inf')

        left = 0
        
        for i in range(n):
            s += arr[i]

            while s > target:
                s -= arr[left]
                left += 1

            min_len = best[-1]
            if s == target:                
                curr_len = i - left + 1
                min_len = min(min_len, curr_len) 

                ans = min(ans, curr_len + best[left])
                
            best.append(min_len)

        return -1 if ans == float('inf') else ans
                           
# @lc code=end

if __name__ == "__main__":
    test(Solution().minSumOfLengthsWindow,
        # ('arr = [3,2,2,4,3], target = 3', 2),
        # ('arr = [7,3,4,7], target = 7', 2),
        ('arr = [4,3,2,6,2,3,4], target = 6', -1),
        # (([1,6,1], 7), -1),
        # ('arr = [3,1,1,1,5,1,2,1], target = 3', 3),

        
    )