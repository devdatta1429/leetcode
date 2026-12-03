class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        total = sum(arr[:k])
        count = 0  
        # avg = total // k
        
        # arr = [11,13,17] for this elements we have to check 
        if total >= k * threshold : # if avg >= threshold:
                count+=1

        for i in range(k,len(arr)):
            total -= arr[i-k]
            total += arr[i]
            # avg = total // k

            # if avg >= threshold:
            if total >= k * threshold : 
                count+=1

        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna