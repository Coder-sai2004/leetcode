class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        ans = x
        while (t >= fastRate and ans < 70) or (t >= slowRate and ans >= 70):
            if ans == 100:
                break
            
            if ans < 70:
                t -= fastRate
                ans += 1
            else:
                t -= slowRate
                ans += 1
            
        return ans