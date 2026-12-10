class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)
        while left < right:
            middle = (right - left) // 2 + left 
            if self.canEat(piles, middle, h):
                right = middle
            else:
                left = middle + 1
        return left
    @staticmethod
    def canEat(piles, speed, h):
        return sum([(i+speed-1) // speed for i in piles]) <= h
