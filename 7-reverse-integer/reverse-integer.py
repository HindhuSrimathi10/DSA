class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1
        sign = -1 if x < 0 else 1
        x = abs(x)
        result = 0

        while x > 0:
            digit = x % 10      # take last digit
            x = x // 10         # remove it

            if result > (INT_MAX - digit) // 10:
                return 0        # would overflow

            result = result * 10 + digit

        return sign * result