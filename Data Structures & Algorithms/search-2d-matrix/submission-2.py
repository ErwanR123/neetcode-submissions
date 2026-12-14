class Solution:

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for raw in matrix:
            if target in set(raw):
                return True

        return False 
