class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
            

            

            
            lm, ln  = 0, 0  
            um, un = len(matrix)-1, len(matrix[0])-1
            #m search 


            
            while um >= lm:
                m = (um + lm) // 2 
                
                if matrix[m][-1] < target:
                    lm = m + 1
                elif matrix[m][0] > target:
                    um = m - 1 
                else:
                    break 

            while un >= ln:
                n = (un + ln)//2 
                if matrix[m][n] < target :
                    ln =  n + 1 
                elif matrix[m][n] > target:
                    un = n - 1 
                else:
                    return True
            return False  
                
                


