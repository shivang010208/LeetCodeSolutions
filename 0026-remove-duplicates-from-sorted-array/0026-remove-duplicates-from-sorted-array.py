import numpy as np


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        uniquearray = np.unique(nums)
        k = len(uniquearray)

        # Modify nums in-place with the unique values at the front
        nums[:k] = uniquearray.tolist()

        return k