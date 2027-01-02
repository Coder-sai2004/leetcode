class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1

        for ch in s:
            if ch.isdigit():
                val = int(ch)

                if val > first:
                    second = first
                    first = val
                
                elif val > second and val < first:
                    second = val
                    
        return second