class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        answer=[]
        board = [["."] * n for _ in range(n)]
        
        

        def isvalid(board,row,col):
            #check upwards, i-1

            for i in range(row-1,-1, -1):
                if board[i][col] == "Q":
                    return False

            #check up left diagonal, i-1, j-1
            i = row-1
            j = col-1
            while i>=0 and j>=0:
                if board[i][j] == "Q":
                    return False
                i-=1
                j-=1


            #check up right, i-1, j+1 --- make diagram
            i = row-1
            j = col+1
            while i>=0 and j<n:
                if board[i][j] == "Q":
                    return False
                i-=1
                j+=1
            
            return True
        def solve(board, row):

            if row == n:
                answer.append(["".join(r) for r in board])
                return
            
            for col in range(n):

                if isvalid(board,row,col):
                    board[row][col] = "Q"

                    solve(board, row+1)

                    board[row][col] = "."
                    
        solve(board,0)
        return answer

            

        