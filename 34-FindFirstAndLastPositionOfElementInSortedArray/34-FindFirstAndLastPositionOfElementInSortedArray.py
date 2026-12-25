# Last updated: 12/25/2026, 6:34:13 PM
class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        n = len(nums)
        if n == 0:
            return [-1, -1]

        # Step 1: Find ANY occurrence of target
        left, right = 0, n - 1
        found = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                found = mid
                break
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        if found == -1:
            return [-1, -1]

        # Step 2: Binary search in [0 .. found] for the FIRST occurrence
        left, right = 0, found
        first = found
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                first = mid
                # If left neighbor is different (or we're at index 0), we found the start
                if mid == 0 or nums[mid - 1] != target:
                    break
                right = mid - 1  # otherwise keep searching left
            else:
                # nums[mid] < target (since array is sorted and mid <= found)
                left = mid + 1

        # Step 3: Binary search in [found .. n - 1] for the LAST occurrence
        left, right = found, n - 1
        last = found
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                last = mid
                # If right neighbor is different (or we're at the end), we found the end
                if mid == n - 1 or nums[mid + 1] != target:
                    break
                left = mid + 1  # otherwise keep searching right
            else:
                # nums[mid] > target (since array is sorted and mid >= found)
                right = mid - 1

        return [first, last]
