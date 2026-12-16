class Solution(object):

  def fourSum(self, nums, target):
    if len(nums) < 4:
      return []
    nums.sort()
    final = []

    for i in range(len(nums) - 3):
      # Fix 1: Skip duplicate 1st elements
      if i > 0 and nums[i] == nums[i - 1]:
        continue
      k = nums[i]
      templist = nums[i + 1 :]
      final.extend(self.threeSum(k, templist, target - k))
    return final

  def threeSum(self, digit, nums, target):
    final = []
    n = len(nums)

    for i in range(n - 2):
      # Already fixed: Skip duplicate 2nd elements
      if i > 0 and nums[i] == nums[i - 1]:
        continue
      left = i + 1
      right = n - 1

      while left < right:
        total = nums[i] + nums[left] + nums[right]
        if total == target:
          final.append([digit, nums[i], nums[left], nums[right]])
          left += 1
          right -= 1
          # Fix 2: Skip duplicate 3rd and 4th elements
          while left < right and nums[left] == nums[left - 1]:
            left += 1
          while left < right and nums[right] == nums[right + 1]:
            right -= 1
        elif total < target:
          left += 1
        else:
          right -= 1
    return final