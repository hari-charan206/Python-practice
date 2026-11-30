class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        rev = sign * int(str(abs(x))[::-1])

        if rev < -2**31 or rev > 2**31 - 1:
            return 0
        return rev

#Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.
