# 我们定义 arr 是 山形数组 当且仅当它满足：

# arr.length >= 3
# 存在某个下标 i （从 0 开始） 满足 0 < i < arr.length - 1 且：
# arr[0] < arr[1] < ... < arr[i - 1] < arr[i]
# arr[i] > arr[i + 1] > ... > arr[arr.length - 1]
# 给你整数数组 nums​ ，请你返回将 nums 变成 山形状数组 的​ 最少 删除次数。



class Solution:
    def minimumMountainRemovals(self, nums: list[int]) -> int:
        l = len(nums)
        incr, decr = [1]*l, [0]*l
        for i in range(l):
            for j in range(i):
                if nums[j] < nums[i]:
                    incr[i] = max(incr[i], incr[j]+1)
                elif nums[j] > nums[i]:
                    # shift from incr to decr
                    if incr[j] > 1:
                        decr[i] = max(decr[i],incr[j]+1)
                    # continue decreasing
                    if decr[j] > 2:
                        decr[i] = max(decr[i], decr[j]+1)
        return l - max(decr)
