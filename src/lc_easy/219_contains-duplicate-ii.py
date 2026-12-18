# https://leetcode.com/problems/contains-duplicate-ii/

# Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.

from typing import List

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        i, j = 0, 1
        while j < len(nums):
            if nums[i] == nums[j]:
                if abs(i - j) <= k:
                    return True
        
        return False
        #case 1: nums[i] == nums[j]
        #case 2: abs(i - j) <= k

cases = [
    {
        'input': ([1, 2, 3, 1], 3),
        'solution': True
    },
    {
        'input': ([1, 0, 1, 1], 1),
        'solution': True
    },
    {
        'input': ([1, 2, 3, 1, 2, 3], 2),
        'solution': False
    }
]

from tests import TestSuite
test_suite = TestSuite(
    **{
        'testcases': cases,
        'func': Solution().containsNearbyDuplicate
    }
)
test_suite.run_tests()