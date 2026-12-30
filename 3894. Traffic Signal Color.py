from lc_test import *

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer and timer <= 90:
            return "Red"
        else:
            return "Invalid"
   

if __name__ == "__main__":
    test(Solution(),
        (60, "Red"),
    )