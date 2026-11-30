class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = ""

        for i in range(len(s)):
            a = i
            b = i

            while a >= 0 and b< len(s) and s[a]==s[b]:
                current = s[a:b+1]

                if len(current) > len(longest):
                    longest = current
                a-=1
                b+=1
            
            a = i
            b = i+1
            while a >= 0 and b< len(s) and s[a]==s[b]:
                current = s[a:b+1]

                if len(current) > len(longest):
                    longest = current
                a-=1
                b+=1

        return longest   
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna