LEETCODE SOLUTIONS
3. Longest Substring Without Repeating Characters
  class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            max_length = max(max_length, right - left + 1)

        return max_length

Data Structures: String, Set
1. Initialize a set: seen = set() to store unique characters in the current substring.
2. Initialize left pointer: left = 0 to track the starting position of the sliding window.
3. Initialize maximum length: max_length = 0 to store the longest substring length found.
4. Loop: for right in range(len(s)) – traverse the string using the right pointer.
5. Check duplicates: while s[right] in seen – if the current character already exists in the window, remove characters from the left.
6. Remove duplicate: seen.remove(s[left]) and move left += 1 until the window contains no duplicate.
7. Add character: seen.add(s[right]) to include the current character in the window.
8. Calculate window length: right - left + 1.
9. Update maximum length: max_length = max(max_length, right - left + 1).
10. Return: return max_length to get the length of the longest substring without repeating characters.