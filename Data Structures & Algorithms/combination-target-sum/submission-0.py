class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        subsets = []
        cur_sub = []
        def dfs(i):
            if i >= len(nums) or sum(cur_sub) > target:
                return

            if sum(cur_sub) == target:
                subsets.append(cur_sub.copy())
                return

            cur_sub.append(nums[i])
            dfs(i) # same number can be picked unlimited number of times
            cur_sub.pop()
            dfs(i+1)
        
        dfs(0)
        return subsets
