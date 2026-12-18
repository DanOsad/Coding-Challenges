# https://leetcode.com/problems/decode-ways/
class Solution:
    def numDecodings(self, s: str) -> int:

        abc = "abcdefghijklmnopqrstuvwxyz"
        num_of_decodings = 0
        enumerated_abc = { i: c for i, c in enumerate(abc, 1) }

        i, j = 0, 1
        
        if s[i] not in enumerated_abc:
            return 0
        
        
        # done = False

        # while not done:
        #     s_split = s.split(maxsplit=2)
        #     print(s_split)

        while j <= len(s):
            to_check = int(s[i])
            print(f'Checking index {i} => {to_check} in enumerated_abc: {to_check in enumerated_abc}')
            double_to_check = int(s[i:j+1])
            print(f'Checking index {i}:{j+1} => {double_to_check} in enumerated_abc: {double_to_check in enumerated_abc}')
            if to_check in enumerated_abc:
                num_of_decodings += 1
            if double_to_check in enumerated_abc:
                num_of_decodings += 1
            i += 1
            j += 1
        return num_of_decodings



cases = [
    {
        'input': '12',
        'solution': 2
    },
    {
        'input': '226',
        'solution': 3
    },
    {
        'input': '06',
        'solution': 0
    }
]

from tests import TestSuite
test_suite = TestSuite(
    **{
        'testcases': cases,
        'func': Solution().numDecodings
    }
)
test_suite.run_tests()