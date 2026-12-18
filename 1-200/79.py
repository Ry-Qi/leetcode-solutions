# 79. 单词搜索
# 给定一个 m x n 二维字符网格 board 和一个字符串单词 word。如果 word 存在于网格中，返回 true；否则，返回 false。

# 单词必须按照字母顺序，通过相邻的单元格内的字母构成，其中“相邻”单元格是那些水平相邻或垂直相邻的单元格。
# 同一个单元格内的字母不允许被重复使用。



class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        visited = set()
        def helper(w, i, j):
            if len(w)==0:
                return True
            nonlocal m,n,board
            if i<0 or i>=m or j<0 or j>=n:
                return False
            if (i, j) in visited:  # 把 visited 提到调用 helper 之前，也可以，这样就不用 23 行的判断了
                return False
            if board[i][j] != w[0]:
                return False
            if len(w)==1:
                return True
            visited.add((i, j))
            for x, y in ((i+1, j), (i-1, j), (i,j+1), (i, j-1)):
                if (x,y) not in visited and helper(w[1:], x, y):
                    return True
            visited.discard((i, j))
            return False
        for i in range(m):
            for j in range(n):
                if helper(word, i, j):
                    return True
        return False
