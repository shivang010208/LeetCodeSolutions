
class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        i = 0
        n = len(s)
        sign = 1
        num = 0

        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        # 1. Skip leading spaces
        while i < n and s[i] == ' ':
            i += 1

        # 2. Check the sign
        if i < n and (s[i] == '+' or s[i] == '-'):
            if s[i] == '-':
                sign = -1
            i += 1

        # 3. Read digits and build the number
        while i < n and s[i] >= '0' and s[i] <= '9':
            digit = ord(s[i]) - ord('0')

            num = num * 10 + digit

            # 4. Check the 32-bit integer range
            if sign * num > INT_MAX:
                return INT_MAX
            if sign * num < INT_MIN:
                return INT_MIN

            i += 1

        return sign * num
