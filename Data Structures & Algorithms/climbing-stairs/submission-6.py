class Solution:
    #Time: O(n) Space: O(1)
    # steps                  0 1 2 3 4 5
    # how many ways to reach 8 5 3 2 1 1
    # example you are on step 5 how many steps to reach 5 -> 1 way
    # example you are on step 4 how many ways to reach step 5 -> 1 way
    # because taking two steps will shoot to 6
    # example  you are at step 3 it will be 2 ways to reach 5
    #  you can take 1+1 steps or 2 steps = 2 ways 
    # notice each iteration depends on the prev 2 we dont need to recalculate
    #   <--   p1 p2
    #dynamic programming bottom-up
    #[num1,num2]
    def climbStairs(self, n: int) -> int:
        num1  = 1
        num2  = 1
        for i in range(n-1):
            tmp = num2
            num2 = num1 + num2
            num1 = tmp
        return num2

    
    # do it in mess complexity Time O(n) Space O(1)
        