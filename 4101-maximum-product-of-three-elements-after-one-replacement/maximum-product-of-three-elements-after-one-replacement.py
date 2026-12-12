class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if nums[i] < 0:
                nums[i] = nums[i] * -1
        a = max(nums)
        nums.remove(a)
        b = max(nums)
        return a * b * 10**5