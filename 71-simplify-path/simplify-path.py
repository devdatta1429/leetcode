

class Solution:
    def simplifyPath(self, path: str) -> str:
        lst = []
        path = path.split("/")

        for i in path:
            # If i is empty or "." (current directory), skip it
            if i == "" or i == ".":
                continue
            elif i == "..":
                # if list is empty it will give index error
                if len(lst) > 0:
                    lst.pop()
            else:
                lst.append(i)

        return "/" + "/".join(lst)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna