# Last updated: 12/25/2026, 6:33:43 PM
class Solution(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        result=[]
        nums=[x for x in range(1,10)]
        def backtrack(index,ans,remaining):
            if len(ans)==k and remaining==0:
                result.append(list(ans))
                return
            if len(ans)==k and remaining!=0:
                return
            for i in range(index,len(nums)):
                ans.append(nums[i])
                backtrack(i+1,ans,remaining-nums[i])
                ans.pop()
        backtrack(0,[],n)
        return result