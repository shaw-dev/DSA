class MedianFinder:

    def __init__(self):
        self.heap_max=[]
        self.heap_min =[]

        

    def addNum(self, num: int) -> None:

        if not self.heap_max:
            heapq.heappush_max(self.heap_max, num)

        elif self.heap_max[0] < num:
            heapq.heappush(self.heap_min, num)

        else:
            heapq.heappush_max(self.heap_max, num)

        if len(self.heap_max) > len(self.heap_min) + 1:
            val = heapq.heappop_max(self.heap_max)
            heapq.heappush(self.heap_min, val)

        elif len(self.heap_max) < len(self.heap_min):
            val = heapq.heappop(self.heap_min)
            heapq.heappush_max(self.heap_max, val)
            
        
        
    def findMedian(self) -> float:
        answer=0
        if  len(self.heap_max) == len(self.heap_min):
            answer= ((self.heap_max[0]+self.heap_min[0])/2)
        else:
            answer = self.heap_max[0]
        return answer
        
        
        