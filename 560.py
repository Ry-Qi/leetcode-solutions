# 560. 和为 k 的子数组
# 给你一个整数数组 nums 和一个整数 k ，请你统计并返回 该数组中和为 k 的子数组的个数 。

# 子数组是数组中元素的连续非空序列。

# 示例 1：

# 输入：nums = [1,1,1], k = 2
# 输出：2
# 示例 2：

# 输入：nums = [1,2,3], k = 3
# 输出：2

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res, curSum = 0, 0
        preSum = [0]
        for n in nums:
            preSum.append(preSum[-1]+n)
        # sum[i,j] = preSum[j+1] - preSum[i]
        # for i in range(len(nums)):
        #     for j in range(i, len(nums)):
        #         if preSum[j+1]-preSum[i]==k:
        #             res += 1
        seen = defaultdict(int)
        # preSum[i] - x = k
        seen[0] += 1
        for i in range(len(nums)):
            res += seen[preSum[i+1]-k]
            seen[preSum[i+1]]+=1
        return res
