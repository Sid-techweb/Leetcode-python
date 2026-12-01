class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        capacity.sort(reverse=True)
        tot = sum(apple)
        count = 0
        for i in capacity:
            tot -= i
            count += 1
            if tot <= 0:
                return count