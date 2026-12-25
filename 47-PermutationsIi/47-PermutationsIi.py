# Last updated: 12/25/2026, 6:33:56 PM
import numpy as np
class Solution(object):
    def permuteUnique(self, nums):
        ans = []
        self.getperm(nums, 0, ans)
        final = np.array(ans) 
        final1 = np.unique(final,axis=0)
        final1 = final1.tolist()
        return final1

    def getperm(self, arr, index, ans):
        if index == len(arr):
            ans.append(arr[:])
            return
        # i is the index
        for i in range(index, len(arr)):
            arr[index], arr[i] = arr[i], arr[index]
            self.getperm(arr, index + 1, ans)
            arr[index], arr[i] = arr[i], arr[index]
