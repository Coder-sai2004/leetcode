class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        if area == 1:
            return [1,1]
        res = []
        mi = float('inf')
        for i in range(1,area):
            if area % i == 0 and abs(i - (area//i)) < mi:
                res = [area//i,i]
                mi = abs(i - (area//i))
        return res