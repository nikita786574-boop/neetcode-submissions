
class Solution:
    @staticmethod
    def idx_to(idx: int, n: int) -> tuple[int, int]:
        return idx // n, idx % n
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        n = len(matrix[0])
        m = len(matrix)
        left = 0
        right = n * m - 1
        if target < matrix[0][0]:
            return False
        if target > matrix[m - 1][n - 1]:
            return False
            
        while left <= right:
            middle = (right - left) // 2 + left
            idx_m, idx_n = self.idx_to(middle, n)
            if target > matrix[idx_m][idx_n]:
                left = middle + 1
                continue
            if target < matrix[idx_m][idx_n]:
                right = middle - 1
                continue
            if target == matrix[idx_m][idx_n]:
                return True
        return False

