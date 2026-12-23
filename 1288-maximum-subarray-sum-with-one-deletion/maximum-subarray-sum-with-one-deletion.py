
class Solution:
    def maximumSum(self, arr: List[int]) -> int:

        # Maximum sum without deleting any element
        no_delete = arr[0]

        # Maximum sum after deleting one element
        one_delete = 0

        # Store the final answer
        ans = arr[0]

        for i in range(1, len(arr)):

            # Option 1: Delete current element
            # Option 2: Keep current element
            one_delete = max(no_delete, one_delete + arr[i])

            # Maximum sum without deletion
            no_delete = max(arr[i], no_delete + arr[i])

            # Update answer
            ans = max(ans, no_delete, one_delete)

        return ans


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna