# 岛屿数量
# 给你一个由 '1'（陆地）和 '0'（水）组成的的二维网格，请你计算网格中岛屿的数量。

# 岛屿总是被水包围，并且每座岛屿只能由水平方向和/或竖直方向上相邻的陆地连接形成。

# 此外，你可以假设该网格的四条边均被水包围。




class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        def dfs(i, j):
            if grid[i][j]!='1':
                return False
            grid[i][j] = '0'
            for nx, ny in ((i+1, j), (i-1, j),(i, j+1),(i,j-1)):
                if nx<0 or nx>=m or ny<0 or ny>=n or grid[nx][ny]!='1':
                    continue
                dfs(nx, ny)
            return True
        res = 0
        for i in range(m):
            for j in range(n):
                if dfs(i, j):
                    res +=1
        return res
