class Solution:
    def isHappy(self, n: int) -> bool:

        all_total = n
        lst = []
        while all_total>=1:
            if all_total == 1:
                return True
            elif all_total in lst:
                return False
            else:
                lst.append(all_total)
                total = 0
                for i in str(all_total):
                    total += int(i)**2

                all_total = total
        



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna