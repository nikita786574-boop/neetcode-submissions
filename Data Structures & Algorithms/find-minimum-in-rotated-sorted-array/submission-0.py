class Solution:
    def findMin(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            middle = (right - left) // 2 + left
            if nums[middle] < nums[right]:
                right = middle
            elif nums[middle] < nums[left]:
                left = middle
            else:
                left = middle + 1
        return nums[right]