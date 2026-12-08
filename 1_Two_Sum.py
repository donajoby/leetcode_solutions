LEETCODE SOLUTIONS
1. Two Sum
class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

Data Structure
1. First loop selects the first number.
2. Second loop selects the next number.
3. Adds both numbers.
4. Checks whether their sum equals the target.
5. Returns their indices if the condition is satisfied.