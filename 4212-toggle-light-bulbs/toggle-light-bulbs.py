class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}
        res = []

        for v in bulbs:
            d[v] = "off"
        
        for v in bulbs:
            if d[v] == "off":
                d[v] = "on"
            else:
                d[v] = "off"

        for k,v in d.items():
            if d[k] == "on":
                res.append(k)
        
        return sorted(res)