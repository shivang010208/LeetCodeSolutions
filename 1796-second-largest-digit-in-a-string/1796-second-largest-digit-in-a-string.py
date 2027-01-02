class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        ans=[]
        for i in range(len(s)):
            if s[i].isdigit():
                ans.append(s[i])
        if len(ans)==0:
            return -1
        list2=sorted(ans)
        max=list2[-1]
        idx=list2.index(max)
        if idx==0:
            return -1
        else:
            return int(list2[idx-1])
