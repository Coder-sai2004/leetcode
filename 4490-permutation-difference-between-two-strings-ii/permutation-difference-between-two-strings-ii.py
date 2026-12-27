from collections import defaultdict
class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        left = defaultdict(list)
        right = defaultdict(list)
        temp = set(s)
        ans = 0

        for i in range(len(s)):
            left[s[i]].append(i)
            right[t[i]].append(i)

        for ch in temp:
            for i in range(len(left[ch])):
                ans += abs(left[ch][i] - right[ch][i])

        return ans