LEETCODE SOLUTIONS
8. String to Integer (atoi)
Data Structure: String
   class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)

        # Step 1: Skip leading whitespace
        while i < n and s[i] == " ":
            i += 1

        # Step 2: Handle sign
        sign = 1

        if i < n and s[i] == "-":
            sign = -1
            i += 1
        elif i < n and s[i] == "+":
            sign = 1
            i += 1

        # Step 3: Initialize number
        num = 0

        # Step 4: Read digits
        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord("0")
            num = num * 10 + digit
            i += 1

        # Step 5: Apply sign
        num *= sign

        # Step 6: Handle overflow
        INT_MIN = -2**31
        INT_MAX = 2**31 - 1

        if num < INT_MIN:
            return INT_MIN

        if num > INT_MAX:
            return INT_MAX

        # Step 7: Return result
        return num

Data Structure: Integer
1. Initialize index: Set i = 0 to traverse the string.
2. Skip whitespace: Ignore leading spaces.
3. Handle sign: Determine whether the number is positive or negative.
4. Initialize number: Set num = 0 to store the converted integer.
5. Extract digit: Convert each numeric character using ord(s[i]) - ord("0").
6. Build number: Use num = num * 10 + digit to construct the integer.
7. Stop at non-digit: Stop reading when a non-digit character is encountered.
8. Apply sign: Multiply the accumulated number by the sign.
9. Handle overflow: Clamp the result to the 32-bit signed integer range [-2³¹, 2³¹ - 1].
10. Return: Return the final integer.