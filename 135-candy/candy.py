class Solution:
    def candy(self, ratings: list[int]) -> int:
        # count = [1] *  len(ratings)

        # for i in range(1, n):
        #     if ratings[i-1] < ratings[i]:
        #         count[i] = count[i-1] + 1

        # for i in range(1, n):
        #     if ratings[-i-1] > ratings[-i]:
        #         count[-i-1] = max(count[-i-1], count[-i] + 1)

        # return sum(count)

        n = len(ratings)
        count = [1] * n
        

        # First pass: Left to Right
        for i in range(1, n):
            if ratings[i] > ratings[i-1]:
                count[i] = count[i-1] + 1
            #   ratings = [1, 3, 4, 2, 1]
            #   count   = [1, 2, 3, 1, 1] 
            #   value[3] < [4] should be greater than previous value so we add previous +=1 


        # Second pass: Right to Left
        for i in range(1, n):
            if ratings[-i-1] > ratings[-i]:
                count[-i-1] = max(count[-i-1], count[-i] + 1)
            #   ratings = [1, 2, 3, 2, 1]
            #   count   = [1, 2, 3, 1, 1]
            #   value[2] > [1] that value greater than previous value 
        """ ratings[-3] > ratings[-2]
            3 > 2  # True

            count[-3] = count[-2] + 1
            = 1 + 1
            = 2 
            
            count = [1, 2, 2, 1, 1]
            """

        return sum(count)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna