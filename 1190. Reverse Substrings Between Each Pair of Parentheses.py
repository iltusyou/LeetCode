class Solution:
    def reverseParentheses(self, s: str) -> str:

        stack = [[]]

        for x in s:
            if x == '(':                
                stack.append([])

            elif x == ')':
                last = stack.pop()
                while last:
                    stack[-1].append(last.pop())
                    
            else:
                stack[-1].append(x)

        ans = ''.join(stack[0])
        return ans
            

        

s = "aa(ed(et(oc))el)bb"

        
        
        



# s = "(u(love)i)"

sol = Solution()
ans = sol.reverseParentheses(s)
print(ans)