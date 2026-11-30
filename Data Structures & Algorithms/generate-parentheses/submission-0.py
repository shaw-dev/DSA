class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        result =[]
        def dfs(curr):
            if len(curr) == 2*n:
                if Isvalid(curr):

                    result.append("".join(curr))
                return
            
            curr.append("(")
            dfs(curr)

            curr.pop()

            curr.append(")")
            dfs(curr)
            curr.pop()
        

        def Isvalid(curr):

            stack=[]
            for i in curr:
                if i == "(":
                    stack.append(i)
                if i == ")":
                    if not stack:
                        return False
                    stack.pop()
            
            return len(stack) == 0
        dfs([])
        return result

            

        