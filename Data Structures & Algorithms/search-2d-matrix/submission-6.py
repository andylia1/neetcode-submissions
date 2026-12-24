class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            l, r = 0, len(matrix[i]) - 1
            
            if matrix[i][l] > target:
                return False

            if matrix[i][r] < target:
                continue
            
            while l <= r:
                m = (l + r) // 2

                if matrix[i][m] == target:
                    return True
                elif matrix[i][m] > target:
                    r = m - 1
                else:
                    l = m + 1
        return False