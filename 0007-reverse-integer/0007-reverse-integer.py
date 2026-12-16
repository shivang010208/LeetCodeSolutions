class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        k = 1 if x > 0 else -1

        s = str(x * k)
        num = 0
        k1 = 1

        for i in range(len(s)):
            num = num + int(s[i]) * k1
            k1 = k1 * 10

        num = num * k

        if num > 2**31 - 1 or num < -(2**31):
            num = 0

        return num