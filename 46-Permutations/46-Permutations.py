# Last updated: 12/25/2026, 6:33:57 PM

class Solution(object):
    def permute(self, nums):
        ans=[]
        self.getperm(nums, 0, ans)
        return ans
    def getperm(self, arr, index, ans):
        if index == len(arr):
            ans.append(arr[:])
            return
        # i is the index
        for i in range(index, len(arr)):
            arr[index], arr[i] = arr[i], arr[index]
            self.getperm(arr, index + 1, ans)
            arr[index], arr[i] = arr[i], arr[index]