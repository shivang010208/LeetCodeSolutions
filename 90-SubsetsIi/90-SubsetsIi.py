# Last updated: 12/25/2026, 6:33:44 PM
class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        result=[]
        def backtrack(index,path):
            result.append(list(path))
            for i in range(index,len(nums)):
                path.append(nums[i])
                backtrack(i+1,path)
                path.pop()
        backtrack(0,[])
        return [list(x) for x in set(tuple(x) for x in result)]