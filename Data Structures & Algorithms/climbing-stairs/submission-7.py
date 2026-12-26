# Top-Down DP (Recursion)
# Idea: Start with the big problem and break it into smaller problems.
# class Solution:
#     def climbStairs(self, n: int) -> int:
        
#         def helper(i):
#             if i == 1:
#                 return 1
#             if i == 2:
#                 return 2
#             return helper(i-2) + helper(i-1)
#         return helper(n)
        

# Top-Down DP (Recursion + Memoization)
# Idea: Start with the big problem and break it into smaller problems.
class Solution:
    def climbStairs(self, n: int) -> int:
        memo ={}
        def helper(i):
            
            if i == 1:
                return 1
            if i == 2:
                return 2
            if i in memo:
                return memo[i]
            memo[i] =  helper(i-2) + helper(i-1)
            return memo[i]
        return helper(n)
