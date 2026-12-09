class Solution:
    def replaceDigits(self, s: str) -> str:
        temp = list(s)
        i = 0
        while i < len(temp) and i + 1 < len(temp):
            x = 97 + ((ord(temp[i]) - 97) + int(temp[i + 1])) % 26
            temp[i + 1] = chr(x)
            i += 2

        return "".join(temp)