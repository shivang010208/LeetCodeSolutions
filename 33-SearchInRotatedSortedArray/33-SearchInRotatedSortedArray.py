# Last updated: 12/25/2026, 6:34:16 PM
class Solution(object):
    def find_pivot(self, nums):
        """Finds the index of the minimum element in O(log n)."""
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                # Minimum is strictly to the right of mid
                left = mid + 1
            else:
                # Minimum is at mid or to the left
                right = mid

        return left

    def binary_search(self, nums, left, right, target):
        """Standard binary search on a sorted slice nums[left..right] in O(log n)."""
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        if not nums:
            return -1

        n = len(nums)
        pivot = self.find_pivot(nums)

        # Since both halves [0..pivot-1] and [pivot..n-1] are sorted,
        # just pick the half where target can live (no slicing needed).
        if target >= nums[pivot] and target <= nums[n - 1]:
            return self.binary_search(nums, pivot, n - 1, target)
        else:
            return self.binary_search(nums, 0, pivot - 1, target)