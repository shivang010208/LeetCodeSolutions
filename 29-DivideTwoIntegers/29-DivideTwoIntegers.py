# Last updated: 12/25/2026, 6:34:24 PM
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN = -(2**31)      # -2147483648
        INT_MAX = 2**31 - 1     #  2147483647

        # Edge case: only case that overflows 32-bit signed integer
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Determine final sign BEFORE modifying dividend/divisor
        negative = (dividend < 0) ^ (divisor < 0)

        a = abs(dividend)
        b = abs(divisor)
        k = 0

        while a >= b:
            temp = b
            multiple = 1
            # Double temp as long as it doesn't exceed a
            while a >= (temp << 1):
                temp <<= 1
                multiple <<= 1
            a -= temp
            k += multiple

        return -k if negative else k