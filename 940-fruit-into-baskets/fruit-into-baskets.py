class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        dic = {} 
        left = 0
        max_fruits = 0

        for right in range(len(fruits)):
            # Add current fruit to basket
            fruit = fruits[right]
            dic[fruit] = dic.get(fruit,0) + 1

            # If more than 2 types, shrink window
            while len(dic) > 2 :
                left_fruit = fruits[left]
                dic[left_fruit] -=1
                left +=1

                if dic[left_fruit] == 0:
                    del dic[left_fruit]
            
            # Update maximum fruits collected
            max_fruits = max(max_fruits, right - left + 1)
        return max_fruits

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna