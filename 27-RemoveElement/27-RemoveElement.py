# Last updated: 12/25/2026, 6:34:29 PM
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0  # index for the next valid element
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k