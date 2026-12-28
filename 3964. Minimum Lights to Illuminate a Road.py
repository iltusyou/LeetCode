from lc_test import *

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        
        visible  = [0] * n        

        l = 0
        for i in range(n):
            x = 0 if lights[i] == 0 else lights[i] + 1                
            
            l = max(l-1, x)
            if l > 0:
                visible[i] = 1

        l = 0
        for i in range(n-1, -1, -1):
            x = 0 if lights[i] == 0 else lights[i] + 1                
            
            l = max(l-1, x)
            if l > 0:
                visible[i] = 1        
                
        ans = 0
        c = 0

        for i, x in enumerate(visible):
            if x == 0:
                c += 1

            if x == 1 and c > 0:
                ans += (c+2)//3
                c = 0

        if c > 0:
            ans += (c+2)//3       

        return ans
     
        


        



        






if __name__ == "__main__":
    test(Solution(),
        # ([0,0,0,0], 2),
        # ([0,0,0,2,0], 1),
        ([0,0,0,0,0,0,0,0], 3)
    )