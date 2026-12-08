class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        #pehle hash
        hashmap = {}
        for ch in tasks:
            hashmap[ch] = hashmap.get(ch, 0) + 1
        
        #hahsmap converts inti a max heap

        heap1=[]
        for ch,count in hashmap.items():
            heapq.heappush_max(heap1,(count,ch))
        


        time=0

        while heap1 :
            temp = []
            count=0
            for _ in range(n + 1):
                if heap1:
                    freq,ch = heapq.heappop_max(heap1)
                    freq-=1
                    count+=1
                    if freq>0:
                        temp.append((freq,ch))
            for item in temp:
                heapq.heappush_max(heap1,item)
            
            if not heap1:
                time += count
            else:
                time +=n+1
        return time
                

        
        