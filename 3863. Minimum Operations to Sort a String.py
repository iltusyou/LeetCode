class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)

        mn = mx = s[0]
        mni = mxi = 0
        mni, mxi = 0, 0
        ascending  = True
        
        for i in range(1, n):
            x = s[i]
            if i > 0 and x < s[i-1]:
                ascending = False

            if x < mn:
                mn = x
                mni = i

            if x >= mx:
                mx = x
                mxi = i

        if ascending:
            return 0

        
        if n == 2:
            return -1

        if mni == 0 or mxi == n-1:
            return 1

        if mni == n-1 and mxi == 0:
            return 3

        return 2


# s = "card"
s = "omo"

sol = Solution()
ans = sol.minOperations(s)
print(ans)