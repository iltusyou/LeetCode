from lc_test import *

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for c in s:
            if stack and (abs(ord(c) - ord(stack[-1])) == 1 or abs(ord(c) - ord(stack[-1])) == 25):
                stack.pop()
            else:
                stack.append(c)

            print(stack)

        return ''.join(stack)


        






if __name__ == "__main__":
    test(Solution().resultingString,
        # ("abc", "c"),
        ("az", ""),
    )

print(ord('a')-ord('z'))