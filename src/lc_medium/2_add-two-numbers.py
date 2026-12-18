# https://leetcode.com/problems/add-two-numbers/

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    # Definition for singly-linked list.

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        new_list = []
        for i in range(min(len(l1), len(l2))):
            remainder = 0
            if l1[i] + l2[i] >= 10:
                remainder = 1
            new_node_val = (l1[i] + l2[i]) % 10 + remainder
            new_list.append(new_node_val)
        
        return new_list

cases = [
    {
        'input': ([2, 4, 3], [5, 6, 4]),
        'solution': [7, 0, 8]
    },
    {
        'input': ([0], [0]),
        'solution': [0]
    },
    {
        'input': ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]),
        'solution': [8, 9, 9, 9, 0, 0, 0, 1]
    }
]

from tests import TestSuite
test_suite = TestSuite(
    **{
        'testcases': cases,
        'func': Solution().addTwoNumbers
    }
)
test_suite.run_tests()