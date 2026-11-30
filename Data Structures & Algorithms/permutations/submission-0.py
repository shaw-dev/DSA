class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        answer=[]

        result=[]
        used = set()

        def dfs():
            if len(result) == len(nums):
                answer.append(result.copy())
            
            for num in nums:
                if num in used:
                    continue
                
                result.append(num)
                used.add(num)
                dfs()
                used.remove(num)
                result.pop()

                
        dfs()
        return answer




        