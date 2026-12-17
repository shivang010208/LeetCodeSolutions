class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l = []
        for i in range(len(s)):
            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                l.append(s[i])
            else:
                if len(l) == 0:
                    return False
                if s[i] == ")" and l[-1] == "(":
                    l.pop()
                elif s[i] == "}" and l[-1] == "{":
                    l.pop()
                elif s[i] == "]" and l[-1] == "[":
                    l.pop()
                else:
                    return False
        return len(l) == 0