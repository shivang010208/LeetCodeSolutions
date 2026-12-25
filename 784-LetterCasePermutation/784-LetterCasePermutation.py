# Last updated: 12/25/2026, 6:33:24 PM
class Solution(object):
    def letterCasePermutation(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        nums=[]
        for x in range(len(s)):
            if s[x].isalpha():
                nums.append(x)
        numsarr=[]
        result=[]
        def backtrack(index, ans):
            numsarr.append(ans[:]) 
            for i in range(index, len(nums)):
                ans.append(nums[i])
                backtrack(i + 1, ans)
                ans.pop()

        backtrack(0, [])
        s=s.lower()
        s1=s
        for i in range(len(numsarr)):
            for j in numsarr[i]:
                s=s[:j]+s[j].upper()+s[j+1:]
            result.append(s)
            s=s1
        
        return result
        
        