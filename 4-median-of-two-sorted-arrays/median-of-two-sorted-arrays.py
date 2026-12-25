# class Solution:
#     def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
#         nums = nums1 + nums2
#         nums = sorted(nums)
#         n = len(nums)
#         if n%2==0:
#             return float((nums[n//2] + nums[(n//2)-1])/2 )
#         else:
#             return float(nums[(n//2)])

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        A, B = nums1, nums2

        if len(A) > len(B):
            A, B = B, A

        m, n = len(A), len(B)

        left, right = 0, m

        while left <= right:
            i = (left + right) // 2
            j = (m + n + 1) // 2 - i

            Aleft = A[i - 1] if i > 0 else float('-inf')
            Aright = A[i] if i < m else float('inf')

            Bleft = B[j - 1] if j > 0 else float('-inf')
            Bright = B[j] if j < n else float('inf')

            if Aleft <= Bright and Bleft <= Aright:

                if (m + n) % 2:
                    return float(max(Aleft, Bleft))

                return (max(Aleft, Bleft) +
                        min(Aright, Bright)) / 2

            elif Aleft > Bright:
                right = i - 1

            else:
                left = i + 1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna