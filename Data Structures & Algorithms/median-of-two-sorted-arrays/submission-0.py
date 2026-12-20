class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        
        m, n = len(nums1), len(nums2)
        A = nums1
        B = nums2
        if m > n:
            A, B = nums2, nums1
            m, n = n, m
        left = 0
        right = m
        half = (m + n + 1) // 2 
        while left <= right:
            i = (right - left) // 2 + left
            j = half - i
            Aleft = A[i - 1] if i > 0 else float('-inf')
            Aright = A[i] if i < m else float('inf')

            Bleft = B[j - 1] if j > 0 else float('-inf')
            Bright = B[j] if j < n else float('inf')

            if Aleft <= Bright and Aright >= Bleft:
                if (m + n) % 2 == 1:
                    return max(Aleft, Bleft)
                else:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
            elif Aleft > Bright:
                right = i - 1
            else:
                left = i + 1