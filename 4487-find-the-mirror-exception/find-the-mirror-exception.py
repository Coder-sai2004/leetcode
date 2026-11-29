class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s = set(nums)
        
        for val in s:
            x = int(str(val)[::-1])
            if x not in s:
                return val
        
        return -1