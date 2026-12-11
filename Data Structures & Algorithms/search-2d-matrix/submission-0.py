class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        for row in matrix:
            if row[-1] < target:
                continue
            elif row[-1] > target:
                if target in row:
                    return True
                else:
                    return False
            else:
                return True
            
        return False