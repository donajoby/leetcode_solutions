7. Reverse Integer 
class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)

        reversed_num = 0
        limit = 2**31 - 1 if sign == 1 else 2**31

        while x > 0:
            digit = x % 10

            if reversed_num > limit // 10 or (
                reversed_num == limit // 10 and digit > limit % 10
            ):
                return 0

            reversed_num = reversed_num * 10 + digit
            x //= 10

        return sign * reversed_num

Data Structure: Integer
1. Handle sign: Store whether the number is positive or negative.
2. Convert to positive: Use abs(x) to process digits uniformly.
3. Set limit: Positive numbers have a maximum of 2³¹ - 1; negative numbers can have magnitude 2³¹.
4. Extract digit: Use x % 10 to obtain the last digit.
5. Check overflow before appending: Compare the current reversed number and next digit against the appropriate limit.
6. Return zero: If adding the next digit would exceed the 32-bit range, return 0 immediately.
7. Build reversed number: Use reversed_num = reversed_num * 10 + digit.
8. Remove last digit: Use x //= 10.
9. Return: Restore the original sign and return the reversed integer.