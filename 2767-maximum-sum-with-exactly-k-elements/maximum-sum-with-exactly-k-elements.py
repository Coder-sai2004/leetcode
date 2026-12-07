class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        ans = 0
        v = max(nums)
        while k != 0:
            ans += v
            v += 1
            k -= 1
        return ans