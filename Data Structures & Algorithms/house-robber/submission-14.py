#Recursive Solution top down
#TC O(2^n)
#SC O(n) 
# class Solution:
#     def rob(self, nums: List[int]) -> int:
#         n = len(nums)-1
#         def helper(i):
#             if i == 0:
#                 return nums[0]
#             if i == 1:
#                 return max(nums[0],nums[1])
#             total  = max(nums[i]+helper(i-2),helper(i-1))
#             return total

#         return helper(n)

#memoization top down
#TC O(n)
#SC O(n) 
class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(i):
            if i == 0:
                return nums[0]
            if i == 1:
                return max(nums[0],nums[1])     
            if i in memo:
                return memo[i]
            else:            
                memo[i] = max(nums[i]+helper(i-2),helper(i-1))

                return memo[i]

        if len(nums) == 1:
            return nums[0]
        n = len(nums)-1
        memo = {0:nums[0],1:max(nums[0],nums[1])}
        
        return helper(n)

#Dynamic programming Bottom Up Tabulation 
#TC O(n)
#SC O(n) 
# class Solution:
#     def rob(self,nums:List[int]) -> int:
    
#         n = len(nums)
#         if n == 1:
#             return nums[0]
#         if n == 2:
#             return max(nums[0],nums[1])
#         dp = [0]*n
#         dp[0] = nums[0]
#         dp[1] = max(nums[1],nums[0])

#         for i in range (2,len(nums)):
#             dp[i]= max(nums[i]+dp[i-2],dp[i-1])
#         return dp[n-1]


#Dynamic programming Bottom Up Tabulation with constant SC O(1)
#TC O(n)
#SC O(1) 
# class Solution:
#     def rob(self,nums:List[int]) -> int:
    
#         n = len(nums)
#         if n == 1:
#             return nums[0]

#         dp = [0]*n
#         num2 = nums[0] # 2 steps back
#         num1 = max(nums[1],nums[0]) # 1 step back

#         for i in range (2,len(nums)):
#             total = max(nums[i]+num2,num1)
            

#         return total

