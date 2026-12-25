# Last updated: 12/25/2026, 6:34:19 PM
class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        i = n - 2

        # 1. Scan from right to left to find the first index where nums[i] < nums[i + 1]
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        # 2. If no such index exists, the array is the reverse of the sorted array
        #    -> reverse it in-place to get the sorted ascending array and return
        if i == -1:
            nums.reverse()
            return

        # 3. Scan from right to left to find the first element strictly greater than nums[i]
        j = n - 1
        while nums[j] <= nums[i]:
            j -= 1

        # 4. Swap them
        nums[i], nums[j] = nums[j], nums[i]

        # 5. Reverse the suffix right after index i to make it the smallest possible order
        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1