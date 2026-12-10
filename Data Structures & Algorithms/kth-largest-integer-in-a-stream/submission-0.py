class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.minHeap = nums
        heapq.heapify(self.minHeap) # build min heap
        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap) # keep largest elements by poping we want my min heap to have the largest 3 elements
    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap,val)

        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)

        return self.minHeap[0] # this contains the larges tkth element ex : [2,3,4] the largest 3rd element is 2
        