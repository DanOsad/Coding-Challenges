# https://leetcode.com/problems/reverse-words-in-a-string/
class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        for word in s.strip().split():
            words.append(word)
        return ' '.join(reversed(words))

cases = [
    {
        'input': 'the sky is blue',
        'solution': 'blue is sky the'
    },
    {
        'input': '  hello world  ',
        'solution': 'world hello'
    },
    {
        'input': 'a good   example',
        'solution': 'example good a'
    }
]

from tests import TestSuite
test_suite = TestSuite(
    **{
        'testcases': cases,
        'func': Solution().reverseWords
    }
)
test_suite.run_tests()