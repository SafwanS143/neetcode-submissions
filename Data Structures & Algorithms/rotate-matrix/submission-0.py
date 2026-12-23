class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        for i in range(n//2): 
            for col in range(i, n - i - 1):
                r, c = i, col
                move = matrix[r][c]
                for _ in range(4):
                    nr, nc = c, n - r - 1
                    prev = matrix[nr][nc]
                    matrix[nr][nc] = move
                    r, c = nr, nc
                    move = prev
