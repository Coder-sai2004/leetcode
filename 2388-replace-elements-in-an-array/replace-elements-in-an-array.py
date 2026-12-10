class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index = {}

        for i in range(len(nums)):
            index[nums[i]] = i
        
        for op in operations:
            idx = index[op[0]]
            nums[idx] = op[1]
            index[op[1]] = index.pop(op[0])

        return nums