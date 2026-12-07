class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        v = max(nums) * k
        x = ((k - 1) * k) // 2
        return v + x