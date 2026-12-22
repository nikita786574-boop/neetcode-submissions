from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        d = deque()
        right = k
        for num in nums[:right]:
            while d and d[-1] < num:
                d.pop()
            d.append(num)
        result = [d[0]]
        left = 0
        while right < len(nums):
            left += 1
            right += 1
            num = nums[right-1]
            if d[0] == nums[left - 1]:
                d.popleft()
            while d and d[-1] < num:
                d.pop()
            d.append(num)
            
            result.append(d[0])
        return result
            
            