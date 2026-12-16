class Solution(object):
    def twoSum(self,nums, target):
        l = []
        for i in range(len(nums)):
            c = target - nums[i]
            if c in nums and nums.index(c) != i:
                l.append(i)
                l.append(nums.index(c))
                return l



        