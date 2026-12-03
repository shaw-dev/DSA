class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        result =[]

        def dfs(answer,open,close):

            if len(answer) == 2*n:
                result.append("".join(answer))
                return
            
            if open<n:
                answer.append("(")
                dfs(answer,open+1,close)
                answer.pop()
            if open>close:
                answer.append(")")
                dfs(answer,open,close+1)
                answer.pop()
        dfs([],0,0)

        return result

        
        