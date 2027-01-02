class Solution:
    def removeDuplicates(self, s: str) -> str:
        temp = []
        for ch in s:
            if temp:
                if ch == temp[-1]:
                    temp.pop()
                else:
                    temp.append(ch)
            else:
                temp.append(ch)
        return "".join(temp)