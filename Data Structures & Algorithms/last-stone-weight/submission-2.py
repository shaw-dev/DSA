class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        maxheap = stones
        heapq.heapify_max(maxheap)

        while len(maxheap)>1:
            temp1 = heapq.heappop_max(maxheap)
            temp2= heapq.heappop_max(maxheap)

            if temp1> temp2:
                temp1 -= temp2
                heapq.heappush_max(maxheap,temp1)
            elif temp1==temp2:
                continue
        if maxheap:
            return maxheap[0]
        return 0

        