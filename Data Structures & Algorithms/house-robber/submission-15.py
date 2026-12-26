# Dynamic programming Bottom Up Tabulation with constant SC O(1)
# TC O(n)
# SC O(1) 
class Solution:
    def rob(self,nums:List[int]) -> int:
    
        if len(nums) == 1:
            return nums[0]

        num2 = nums[0] # 2 steps back
        num1 = max(nums[1],nums[0]) # 1 step back
        total = num1

        for i in range (2,len(nums)):
            total = max(nums[i]+num2,num1)
            num2 = num1
            num1 = total

        return total