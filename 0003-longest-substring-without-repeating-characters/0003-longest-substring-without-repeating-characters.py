
class Solution(object):

    def lengthOfLongestSubstring(self, s):
        count = 0
        l = []
        text=s
        for i in range(len(text)):
            l.append(text[i])
            last_index = len(l) - 1 - l[::-1].index(text[i])
            if l.index(text[i]) != last_index:
                del l[0 : l.index(text[i]) + 1]
            length = len(l)
            if length > count:
                count = length
        return count
