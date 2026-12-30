from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        p = 0
        for i in range(len(arr)):
            if freq[arr[i]] == 1:
                p += 1

            if k == p:
                return arr[i]
        return ""        