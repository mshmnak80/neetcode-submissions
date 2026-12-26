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

# Recursive Solution top down
# TC O(2^n)
# SC O(n) 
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
