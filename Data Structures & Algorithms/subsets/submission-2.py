class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        subsets = []
        cur_sub = []

        def dfs(i):
            if i >= len(nums):
                subsets.append(cur_sub.copy())
                return
            
            cur_sub.append(nums[i])

            dfs(i+1)
            cur_sub.pop()
            dfs(i+1)
        dfs(0)
        return subsets