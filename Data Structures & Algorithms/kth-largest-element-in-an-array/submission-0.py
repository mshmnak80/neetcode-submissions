class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxHeap = [-num for num in nums]

        heapq.heapify(maxHeap)
        largest_elements = []
        while k > 0 :
            elem = -heapq.heappop(maxHeap)
            largest_elements.append(elem)
            k-=1
        
        return largest_elements[-1]
    
# class Solution:
#     def findKthLargest(self, nums, k):
#         return heapq.nlargest(k, nums)[-1]

# class Solution:
#     def findKthLargest(self, nums: List[int], k: int) -> int:
#         nums.sort()
#         return nums[len(nums) - k]