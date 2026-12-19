# 给定一个整数数组  nums 和一个正整数 k，找出是否有可能把这个数组分成 k 个非空子集，其总和都相等。




class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        if sum(nums)%k!=0:
            return False
        target = sum(nums)//k
        box = [0]*k
        nums.sort()
        def emplace(i):
            nonlocal k
            if i==len(nums):
                for n in box:
                    if n!=target:
                        return False
                return True
            for j in range(k):
                if box[j]+nums[i]<=target:
                    box[j]+=nums[i]
                    if emplace(i+1):
                        return True
                    box[j]-=nums[i]
                else:
                    break
            return False
        return emplace(0)
