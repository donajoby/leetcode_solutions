LEETCODE SOLUTIONS
6. Zigzag Conversion

class Solution:
    def convert(self, s: str, numRows: int) -> str:

        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows
        currentRow = 0
        direction = -1

        for char in s:
            rows[currentRow] += char

            if currentRow == 0 or currentRow == numRows - 1:
                direction *= -1

            currentRow += direction

        return "".join(rows)

Data Structure: String, List

1. Handle edge cases: If numRows == 1 or rows are greater than or equal to string length, return the original string.
2. Create rows: rows = [""] * numRows creates an empty string for each row to store characters.
3. Initialize pointers: currentRow = 0 tracks the current row, and direction = -1 controls movement direction.
4. Traverse string: Iterate through each character using for char in s.
5. Add character: Append the current character to its corresponding row using rows[currentRow] += char.
6. Change direction: When reaching the first or last row, reverse direction using direction *= -1.
7. Move row: Update currentRow += direction to move down or diagonally upward through the zigzag pattern.
8. Combine rows: "".join(rows) concatenates all rows in order.
9. Return: Return the converted string.