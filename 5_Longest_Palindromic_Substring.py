LEETCODE SOLUTIONS
5. Longest Palindromic Substring
class Solution:
    def longestPalindrome(self, s: str) -> str:

        res = ""

        for i in range(len(s)):

            # Odd length palindrome
            left, right = i, i

            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > len(res):
                    res = s[left:right + 1]

                left -= 1
                right += 1

            # Even length palindrome
            left, right = i, i + 1

            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > len(res):
                    res = s[left:right + 1]

                left -= 1
                right += 1

        return res

Data Structure: String
1. Initialize res = "" to store the longest palindrome found.
2. Iterate through each character using for i in range(len(s)).
3. Odd-length palindrome: Set left = right = i because the center is one character.
4. Expand outward while the left and right characters match and remain within string boundaries.
5. Calculate palindrome length using right - left + 1.
6. If the current palindrome is longer than res, update it using s[left:right + 1].
7. Move left -= 1 and right += 1 to expand outward.
8. Even-length palindrome: Set left = i and right = i + 1 to check palindromes centered between two characters.
9. Repeat the expansion and update the longest palindrome.
10. Return res, which contains the longest palindromic substring.