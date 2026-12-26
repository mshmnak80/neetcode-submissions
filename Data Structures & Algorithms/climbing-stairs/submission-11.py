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
# class Solution:
#     def climbStairs(self, n: int) -> int:
#         memo ={}
#         def helper(i):
            
#             if i == 1:
#                 return 1
#             if i == 2:
#                 return 2
#             if i in memo:
#                 return memo[i]
#             memo[i] =  helper(i-2) + helper(i-1)
#             return memo[i]
#         return helper(n)


# Bottom-Up DP (Iteration)
# Idea: Start with the smallest problems and build toward the big problem.
# class Solution:
#     def climbStairs(self, n: int) -> int:
#         len = range(n)
#         if n == 1:
#             return 1
#         dp = [0]*n

#         dp[0] = 1
#         dp[1] = 2
        
#         for i in range (2,n):
#             dp[i] = dp[i-2] + dp[i-1]
#         return dp[n-1]

# Bottom-Up DP (Iteration) Constant
# Idea: Start with the smallest problems and build toward the big problem.
class Solution:
    def climbStairs(self, n: int) -> int:
        len = range(n)
        if n <=2 :
            return n

        #step 0 1 2 
        # to go to step 1 there is 1 way
        #to go to step 2 there is 2 ways (1+1 or 2 steps) ways = 2
        #[prev2,prev1] --> how many ways
        #  1     2
        prev2  = 1 # 1 way to go to step 1
        prev1  = 2 # 2 ways to go to step 2
        
        # now continue util reach step 5 
        ways = 0
        for i in range (2,n):
            ways =  prev2 + prev1
            prev2 = prev1 
            prev1 = ways
        return ways
    