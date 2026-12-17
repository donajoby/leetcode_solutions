LEETCODE SOLUTIONS
9. Palindrome Number
Data Structure: Integer
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        original = x
        reversed_num = 0

        while x > 0:
            digit = x % 10
            reversed_num = reversed_num * 10 + digit
            x //= 10

        return original == reversed_num
1. Check negative number: If x < 0, return False because negative numbers are not palindromes.
2. Store original number: Save the original value of x in original for comparison later.
3. Initialize reversed number: Set reversed_num = 0 to store the reversed integer.
4. Extract digit: Use x % 10 to obtain the last digit.
5. Build reversed number: Use reversed_num = reversed_num * 10 + digit to construct the reversed integer.
6. Remove last digit: Use x //= 10 to remove the last digit from the original number.
7. Repeat: Continue extracting and appending digits until x becomes 0.
8. Compare: Check whether the original number and reversed number are equal.
9. Return: Return True if they are equal; otherwise, return False.