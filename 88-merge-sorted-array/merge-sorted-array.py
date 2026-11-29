class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        lst = [0]*(m+n)
        cnt = 0

        a=0
        b=0
        while a<m and b<n:
            if nums1[a] < nums2[b]:
                lst[cnt]=nums1[a]
                cnt+=1
                a+=1
            # elif nums2[b] < nums1[a]:
            # What if both values are equal?
            else:
                lst[cnt]=nums2[b]
                cnt+=1
                b+=1

        # This are for one ofthem are very long
        while a<m:
            lst[cnt]=nums1[a]
            cnt+=1
            a+=1
        while b<n:
            lst[cnt]=nums2[b]
            cnt+=1
            b+=1
        
        nums1[:] = lst
        return nums1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna