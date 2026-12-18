# https://leetcode.com/problems/min-cost-climbing-stairs/

from typing import List

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        i = 0
        j = 1
        t = 0
        while j < len(cost):
            if cost[j] > cost[i]:
                t += cost[i]
                j += 1
            else:
                t += cost[j]
                i += 1
                j += 1
        return t

cases = [
    {
        'input': [10, 15, 20],
        'solution': 15
    },
    {
        'input': [1, 100, 1, 1, 1, 100, 1, 1, 100, 1],
        'solution': 6
    }
]

from tests import TestSuite
test_suite = TestSuite(
    **{
        'testcases': cases,
        'func': Solution().minCostClimbingStairs
    }
)
test_suite.run_tests()