class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        maxi=max(nums)
        ans=[]
        mini=min(nums)
        for i in range(mini+1,maxi,1):
            if i not in nums:
                ans.append(i)
                continue
        return ans
