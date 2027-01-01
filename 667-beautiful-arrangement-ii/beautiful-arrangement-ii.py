class Solution:
    def constructArray(self, n: int, k: int) -> list[int]:
        ans = []
        l = 1
        r = l + k
        val = k + 2

        while l < r:
            ans.append(l)
            ans.append(r)
            l += 1
            r -= 1

        if l == r:
            ans.append(l)
        
        while len(ans) < n:
            ans.append(val)
            val += 1

        return ans