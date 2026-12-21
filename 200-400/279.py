# 279. 完全平方数
# 给你一个整数 n，返回 和为 n 的完全平方数的最少数量。

# 完全平方数 是一个整数，其值等于另一个整数的平方；换句话说，其值等于一个整数自乘的积。
# 例如，1、4、9 和 16 都是完全平方数，而 3 和 11 不是。

# 示例 1：

# 输入：n = 12
# 输出：3
# 解释：12 = 4 + 4 + 4
# 示例 2：

# 输入：n = 13
# 输出：2
# 解释：13 = 4 + 9

import math

class Solution:
    def numSquares(self, n: int) -> int:
        absq = set()
        for i in range(n+1):
            absq.add(i*i)
        cache = {0:0, 1:1}
        def dfs(n):
            if n in cache:
                return cache[n]
            res = n
            for i in range(1, n+1):
                if i in absq:
                    res = min(res,1 + dfs(n-i))
            cache[n] = res
            return res

        return dfs(n)


class Solution2:
    def numSquares(self, n: int) -> int:
        absq = set()
        k = 1
        while k*k <= n:
            absq.add(k*k)
            k+=1
        dp = [0,1]
        while len(dp) <= n:
            a = len(dp)
            tail = a
            for s in absq:
                if a-s>=0:
                    tail = min(tail, dp[a-s])

            dp.append(tail+1)

        return dp[-1]
