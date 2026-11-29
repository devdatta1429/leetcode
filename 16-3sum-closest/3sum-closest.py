class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        closest = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) -2 ):
            left = i+1
            right = len(nums)-1

            while left<right:
                total = nums [i] + nums [left] + nums [right]

                if abs(target - total) < abs(target - closest):
                    closest = total
                if total < target :
                    left+=1
                elif target < total:
                    right-=1
                else:
                    return total 

        return closest 
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna