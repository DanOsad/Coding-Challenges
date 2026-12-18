# https://leetcode.com/problems/minimum-depth-of-binary-tree/
from typing import Optional
class Solution:
    # Definition for a binary tree node.
    class TreeNode:
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right
    def minDepth(self, root: Optional[TreeNode]) -> int:
        # min_depth = 0
        # is_leaf = not root.left and not root.right
        # if not is_leaf:
        #     min_depth += 1
        #     self.minDepth(root.left)
        #     self.minDepth(root.right)
        # return min_depth
        visited = []

        def traverse(root):
            pass


cases = [
    {
        'input': '[3,9,20,null,null,15,7]',
        'solution': 2
    },
    {
        'input': '[2,null,3,null,4,null,5,null,6]',
        'solution': 5
    }
]

from tests import TestSuite
test_suite = TestSuite(
    **{
        'testcases': cases,
        'func': Solution().minDepth
    }
)
test_suite.run_tests()