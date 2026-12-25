# Last updated: 12/25/2026, 6:33:52 PM
class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        result=[]
        nums=[x for x in range(1,n+1)]
        def backtrack(index,ans):
            if len(ans)==k:
                result.append(list(ans))
                return 
            for i in range(index,len(nums)):
                ans.append(nums[i])
                backtrack(i+1,ans)
                ans.pop()
        backtrack(0,[])
        return result