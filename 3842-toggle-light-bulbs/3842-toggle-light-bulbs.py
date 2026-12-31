class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        ans=[]
        for i in bulbs:
            if i in ans:
                ans.remove(i)
            else:
                ans.append(i)
        return sorted(ans)