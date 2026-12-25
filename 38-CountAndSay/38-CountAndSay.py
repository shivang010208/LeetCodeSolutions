# Last updated: 12/25/2026, 6:34:08 PM
class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        if n == 1:
            return "1"
        if n == 2:
            return "11"

        base = "11"
        for i in range(n - 2):
            new = ""
            j = 0
            while j < len(base):
                k = 1
                while j < len(base) - 1 and base[j] == base[j + 1]:
                    k += 1
                    j += 1
                new = new + str(k) + base[j]
                j += 1
            base = new

        return base