class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        if x == 0:
            return 0.0
        if n == 0:
            return 1.0
            
        is_negative = n < 0
        n = abs(n)
        
        ans = 1.0
        while n > 0:
            if n % 2 == 1:
                ans *= x
            x *= x
            n //= 2
            
        return 1.0 / ans if is_negative else ans
