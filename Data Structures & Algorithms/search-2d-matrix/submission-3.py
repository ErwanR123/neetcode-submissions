class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        i=0
        j=len(matrix[0])*len(matrix)-1

        while i<=j:
            k=(i+j)//2

            row_idx=k//len(matrix[0])
            col_idx=k%len(matrix[0])
            if matrix[row_idx][col_idx]==target:
                return True
            elif matrix[row_idx][col_idx]<target:
                i=k+1
            else:
                j=k-1
        return False

