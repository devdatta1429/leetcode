class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        a = 0
        b = 0
        n = len(nums)

        total = 0
        less_count=float('inf')
        count = 0

        while b<n:
            if total < target :
                total += nums[b]
                count+=1
                b+=1
            while target <= total:
                less_count = min(less_count, count)
                total -= nums[a]
                count-=1
                a+=1
            
        
        if less_count == float('inf') :
            return 0
        else:
            return less_count
            

