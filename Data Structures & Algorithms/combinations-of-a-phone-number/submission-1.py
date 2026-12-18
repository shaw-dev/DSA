class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        answer=[]
        if not digits:
            return []

        hashmap = {"2":"abc", 
                    "3":"def", 
                    "4":"ghi", 
                    "5":"jkl", 
                    "6":"mno", 
                    "7":"pqrs", 
                    "8":"tuv",
                    "9":"wxyz",
                }
        def dfs(i, digits, words):

            # words =""
           
            if len(words) == len(digits):
                answer.append(words)
                return
            
            characters = hashmap[digits[i]]
            for idx in characters:
                words+= idx #do - add d, then go look for '4'
                dfs(i+1, digits, words) #xplore
                words= words[:-1] #undo
        dfs(0,digits,"")

        return answer
            



        