class Solution:
    def partition(self, s: str) -> List[List[str]]:

        result = []
        subset = []

        def dfs(i):

            if i == len(s):
                result.append(subset.copy())
                return
            
            for j in range(i, len(s)):
                word = s[i:j+1]

                if isvalid(word):
                    subset.append(word)
                    dfs(j+1)
                    # print(subset)
                    subset.pop()

            
        
        def isvalid(subset):
            l =0

            r= len(subset)-1

            while l<=r:
                
                if subset[l] !=subset[r]:
                    return False
                
                l+=1
                r-=1
            return True
        
        dfs(0)
        return result

        