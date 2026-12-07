class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        ans = 0
        i = 0
        while i < k:
            v = max(nums)
            ans += v
            nums.append(v + 1)
            nums.remove(v)
            i += 1
        return ans