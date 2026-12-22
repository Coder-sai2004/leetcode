class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        ans = 0
        idx = 0
        for ch in s:
            freq[ch] = freq.get(ch,0) + 1

        res = sorted(freq.values())
        distinct = len(set(s))

        while distinct > k:
            ans += res[idx]
            distinct -= 1
            idx += 1
            
        return ans