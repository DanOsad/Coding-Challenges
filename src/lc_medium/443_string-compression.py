# https://leetcode.com/problems/string-compression/
from typing import List
class Solution:
    def compress(self, chars: List[str]) -> int:
        s = str()
        i = 0
        new_char = False
        last_char_seen = None
        if len(chars) <= 1:
            return len(chars)
        for c in chars:
            # handle first char in s
            if not len(s):
                last_char_seen = c
                s += c
                i += 1
                continue
            if new_char:
                new_char = not new_char
                s += str(i)
                i = 0
            print(f'len of count is {-len(str(i))-1} for last char index')
            if len(s) and c != s[-len(str(i))+1]:
            # if len(s) and c != last_char_seen:
                new_char = True
                s += c
                i = 1
        print(s)
        return len(s)

cases = [
    {
        'input': ['a', 'a', 'b', 'b', 'c', 'c', 'c'],
        'solution': 6
    },
    {
        'input': ['a'],
        'solution': 1
    },
    {
        'input': ['a', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],
        'solution': 4
    }
]

from tests import TestSuite
test_suite = TestSuite(
    **{
        'testcases': cases,
        'func': Solution().compress
    }
)
test_suite.run_tests()