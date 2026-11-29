class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # nums1[:] = sorted(nums1[:m] + nums2[:n])
        # return nums1[:]
        # Time: O((m+n) log(m+n))
        # Space: O(m+n)


        """ -----------------------------------------"""
        # Optimal approach (Three pointers)
        # Time: O(m+n)
        # Space: O(1)

        a = m - 1
        b = n - 1
        c = m + n - 1

        while b >= 0:
            if a >= 0 and nums1[a] > nums2[b]:
                nums1[c] = nums1[a]
                a -= 1
            else:
                nums1[c] = nums2[b]
                b -= 1

            c -= 1

        """-------------------------------------------
        # Time: O(m+n)
        # Space: O(m+n)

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
        """

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna