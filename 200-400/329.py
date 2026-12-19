# 矩阵最长路径
# 给定一个 m x n 整数矩阵 matrix ，找出其中 最长递增路径 的长度。

# 对于每个单元格，你可以往上，下，左，右四个方向移动。 你 不能 在 对角线 方向上移动或移动到 边界外（即不允许环绕）。



class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        cache = {}
        def dfs(x, y):
            if (x, y) in cache:
                return cache[(x, y)]
            point = matrix[x][y]
            rear = 0
            nonlocal m, n
            for next_x, next_y in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if next_x < 0 or next_x >=m or next_y<0 or next_y >=n or matrix[next_x][next_y] <= point:
                    continue
                rear = max(rear, dfs(next_x, next_y))
            cache[(x, y)] = 1 + rear
            return 1 + rear

        res = 0
        for i in range(m):
            for j in range(n):
                res = max(res, dfs(i, j))

        return res
