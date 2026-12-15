class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            med = (right - left)//2 + left
            if nums[left] == target:
                return left
            if nums[right] == target:
                return right
            if nums[med] == target:
                return med
            if nums[med] < target:
                if nums[left] < nums[med]:
                    left = med + 1
                elif target > nums[left]:
                    right = med - 1
                else:
                    left = med + 1
            elif nums[med] > target:
                if nums[right] > nums[med]:
                    right = med - 1
                elif nums[right] > target:
                    left = med + 1
                else:
                    right = med - 1
                
            else:
                right = left = med
            
        return right if nums[right] == target else -1