class Solution:
    def secondHighest(self, s: str) -> int:
        res = set()

        for ch in s:
            if ch.isdigit():
                res.add(int(ch))

        if len(res) < 2:
            return -1
        return sorted(res)[-2]