class Solution:
    def rob(self, nums: List[int]) -> int:
        
        n = len(nums)
        
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[1],nums[0])
        rob1 = 0
        rob2 = 0
        for i in range(n):

            total = max(nums[i]+rob2,rob1)
            rob2 = rob1
            rob1 = total
        return total