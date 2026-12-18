# 1590. 使数组合能被 p 整除
# 给你一个正整数数组 nums，请你移除 最短 子数组（可以为 空），使得剩余元素的 和 能被 p 整除。不允许 将整个数组都移除。

# 请你返回你需要移除的最短子数组的长度，如果无法满足题目要求，返回 -1。

# 子数组 定义为原数组中连续的一组元素。

# 输入：nums = [3,1,4,2], p = 6
# 输出：1
# 解释：nums 中元素和为 10，不能被 p 整除。我们可以移除子数组 [4] ，剩余元素的和为 6。



class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        total = sum(nums)
        preSum = [0]
        for n in nums:
            preSum.append(preSum[-1]+n)
        r = total%p
        if r==0:
            return 0
        # shortest arr[i,j] ,sum%p==r
        res = float('inf')
        last_seen_pos = {}
        for i in range(0, len(preSum)):
            remain = preSum[i]%p
            prefix = (preSum[i] - r + p)%p
            if prefix in last_seen_pos:
                res = min(res, i - last_seen_pos[prefix])
            last_seen_pos[remain] = i
        if res==float('inf') or res==len(nums):
            return -1
        return res

