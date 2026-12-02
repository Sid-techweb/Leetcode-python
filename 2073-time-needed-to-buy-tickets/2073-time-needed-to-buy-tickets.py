from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = deque(range(len(tickets)))
        second = 0
        while q:
            i = q.popleft()
            tickets[i] -= 1
            second += 1
            if i == k and tickets[i] == 0:
                return second
            if tickets[i] > 0:
                q.append(i)