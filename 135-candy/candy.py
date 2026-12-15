class Solution:
    def candy(self, ratings: list[int]) -> int:
        count = [1] * len(ratings)

        for i in range(1,len(ratings)):
            if ratings[i-1] < ratings[i]:
                count[i]= count[i-1]+1

        for i in range(1,len(ratings)):
            if ratings[-i-1] > ratings[-i]:
                count[-i-1] = max(count[-i-1], count[-i]+1)
            
        return sum(count)
             
            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna