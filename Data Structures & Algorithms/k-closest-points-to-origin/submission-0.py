class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        maxheap = []

        for a,b in points:
            dist = (a ** 2) + (b ** 2)
            maxheap.append([dist,a,b])
        heapq.heapify_max(maxheap)

        while len(maxheap)> k:
            heapq.heappop_max(maxheap)
        res = []
        for dist,a,b in maxheap:
            res.append([a,b])
        return res


        