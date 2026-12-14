class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        subs = []
        cur_sub = []
        nums.sort()

        def dfs(i):
            if i >= len(nums):
                subs.append(cur_sub.copy())
                return

            cur_sub.append(nums[i])

            dfs(i+1)
            cur_sub.pop()
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i +=1
            dfs(i+1)

        dfs(0)
        return subs