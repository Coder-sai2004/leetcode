class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        ans = 0
        cur = 0
        for i in range(len(requests)):
            ans += abs(cur - requests[i])
            cur = requests[i]
        return ans