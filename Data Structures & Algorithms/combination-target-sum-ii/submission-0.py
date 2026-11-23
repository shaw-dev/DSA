class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        result = [] #array 

        answer = [] #final
        candidates.sort()

        def dfs(idx,total):

            if total == target:
                answer.append(result.copy())
                return
            
            if idx == len(candidates):
                return
            if total>target:
                return

            result.append(candidates[idx]) #[1,]

            dfs(idx+1, total + (candidates[idx])) #take done

            result.pop() 
            nextidx=idx+1
            while nextidx<len(candidates) and candidates[nextidx] == candidates[idx]:
                nextidx+=1
            dfs(nextidx,total)
        dfs(0,0)
        return answer

            
            
            

            
        