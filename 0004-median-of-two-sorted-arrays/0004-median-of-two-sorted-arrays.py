class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        nums3 = nums1 + nums2
        nums3.sort()

        n = len(nums3)

        if n % 2 == 1:
            return nums3[n // 2]
        else:
            return (nums3[n // 2] + nums3[n // 2 - 1]) / 2.0