# class Solution:
#     def largestNumber(self, nums: list[int]) -> str:

#         string=""
#         lst=[]
#         cnt=1
#         k=0
#         nums = sorted(nums)
#         while k < len(nums):
#             if len(str(nums[k]))==cnt:
#                 lst.append(nums[k])
#                 k+=1
#             else:
#                 for j in range(len(lst)):
#                     string = string + str(lst.pop())
#                 cnt+=1

#         return string 

from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums: list[int]) -> str:

        def compare(a, b):
            a = str(a)
            b = str(b)

            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            return 0

        nums.sort(key=cmp_to_key(compare))

        result = ''.join(map(str, nums))

        return '0' if result[0] == '0' else result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna