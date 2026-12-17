class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        answer=[]

        hashmap = {"2":"abc", 
                    "3":"def", 
                    "4":"ghi", 
                    "5":"jkl", 
                    "6":"mno", 
                    "7":"pqrs", 
                    "8":"tuv",
                    "9":"wxyz",
                }
        
        def dfs(i, result):
            
            

            if len(result)== len(digits) :
                answer.append(result)
                return
            
            # 3{outer}
            #but need to get the characters firdst
            for ch in hashmap[digits[i]]:
                #dfs of 3 first ig
                dfs(i+1, result+ch)
            
        if digits:
            dfs(0,"")
        return answer
                 



        