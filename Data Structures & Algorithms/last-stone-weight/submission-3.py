class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        stones = [-s for s in stones]
        heapq.heapify(stones)
        stones_length = len(stones)
        while len(stones) >1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)

            if first < second :
                heapq.heappush(stones,-(second-first))

        if stones:
            return abs(stones[0])
        return 0
