from lc_test import *

class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        dic = {}
        for k, v in knowledge:
            dic[k] = v

        stack = []
        for c in s:
            if c == ')':
                k = []
                while stack[-1] != '(':
                    k.append(stack.pop()) 

                key = ''.join(k[::-1])
                stack.pop()
                value = dic[key] if key in dic else '?'

                stack.append(value)
               
            else:
                stack.append(c)

        ans = ''.join(stack)
        return ans
           
    
if __name__ == "__main__":
    test(Solution().evaluate,
        (("(name)is(age)yearsold", [["name","bob"],["age","two"]]), "bobistwoyearsold"),
        (("hi(name)", [["a","b"]]), "hi?"),
        (("(a)(a)(a)aaa", [["a","yes"]]), "yesyesyesaaa"),
    )