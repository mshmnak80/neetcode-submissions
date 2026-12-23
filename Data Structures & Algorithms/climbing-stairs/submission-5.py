class Solution:
    #Time: O(n) Space: O(1)
    # 8 5 3 2 1  1
    #   <--   p1 p2
    def climbStairs(self, n: int) -> int:
        prev1 = 1
        prev2  = 1
        for i in range(n-1):
            tmp = prev1
            prev1 = prev1 + prev2
            prev2 = tmp
        return prev1

    
    # do it in mess complexity Time O(n) Space O(1)
        