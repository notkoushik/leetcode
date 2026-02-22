# Problem: Two Sum (#1) - Easy
# Link: https://leetcode.com/problems/two-sum/
# Time Complexity: O(n²)
# Space Complexity: O(1)

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
