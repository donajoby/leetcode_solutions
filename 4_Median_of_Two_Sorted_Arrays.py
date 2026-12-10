LEETCODE SOLUTIONS
4. Median of Two Sorted Arrays  
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)

        left, right = 0, m

        while left <= right:

            partition1 = (left + right) // 2
            partition2 = (m + n + 1) // 2 - partition1

            maxLeft1 = float('-inf') if partition1 == 0 else nums1[partition1 - 1]
            minRight1 = float('inf') if partition1 == m else nums1[partition1]

            maxLeft2 = float('-inf') if partition2 == 0 else nums2[partition2 - 1]
            minRight2 = float('inf') if partition2 == n else nums2[partition2]

            if maxLeft1 <= minRight2 and maxLeft2 <= minRight1:

                if (m + n) % 2:
                    return float(max(maxLeft1, maxLeft2))

                return (max(maxLeft1, maxLeft2) + min(minRight1, minRight2)) / 2

            elif maxLeft1 > minRight2:
                right = partition1 - 1

            else:
                left = partition1 + 1

Data Structure: Arrays (Python Lists)
1. Ensure smaller array: Binary search is performed on the smaller array to optimize efficiency.
2. Initialize variables: m and n store array lengths. left and right define binary search boundaries.
3. Find partitions: partition1 and partition2 divide both arrays so the left halves contain half of the total elements.
4. Find boundary values: maxLeft1, minRight1, maxLeft2, and minRight2 identify the largest left-side and smallest right-side elements.
5. Check valid partition: If maxLeft1 <= minRight2 and maxLeft2 <= minRight1, both arrays are correctly partitioned.
6. Odd total length: Return the maximum element from the left partitions.
7. Even total length: Return the average of the maximum left-side value and minimum right-side value.
8. Adjust binary search: If partition 1 is too far right, move left. Otherwise, move right.
9. Return median: Once a valid partition is found, calculate the median.