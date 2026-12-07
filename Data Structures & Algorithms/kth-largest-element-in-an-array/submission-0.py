class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        minheap = []
        # heapq.heapify(minheap)
        i =0
        
        while i < len(nums) :
            
            heapq.heappush(minheap,nums[i])
            

            
            if len(minheap)>k:
                heapq.heappop(minheap)
            i+=1
        
        return minheap[0]
        