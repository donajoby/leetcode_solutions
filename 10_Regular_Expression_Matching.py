LEETCODE SOLUTIONS
10. Regular Expression Matching

Data Structure: String
Algorithm: Dynamic Programming (2D DP)

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)

        dp = [[False] * (n + 1) for _ in range(m + 1)]

        dp[0][0] = True

        for j in range(2, n + 1):
            if p[j - 1] == '*':
                dp[0][j] = dp[0][j - 2]

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if p[j - 1] == '.' or s[i - 1] == p[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]

                elif p[j - 1] == '*':
                    dp[i][j] = dp[i][j - 2]

                    if p[j - 2] == '.' or p[j - 2] == s[i - 1]:
                        dp[i][j] = dp[i][j] or dp[i - 1][j]

        return dp[m][n]

1. Get lengths: Store the lengths of string s and pattern p in m and n.
2. Initialize DP table: Create a 2D table filled with False to store matching results.
3. Base condition: Set dp[0][0] = True because two empty strings match.
4. Handle empty string: Check patterns containing * that can match an empty string by removing the preceding character and *.
5. Loop through characters: Iterate through every character in s and p.
6. Check character match: If the pattern character is . or matches the string character, use dp[i-1][j-1].
7. Handle * as zero occurrences: Use dp[i][j-2] to ignore the preceding character and *.
8. Handle * as multiple occurrences: If the preceding pattern character matches the current string character (or is .), use dp[i-1][j] to continue matching.
9. Return result: Return dp[m][n] to check whether the entire string matches the entire pattern.