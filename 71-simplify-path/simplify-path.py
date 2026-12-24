class Solution:
    def simplifyPath(self, path: str) -> str:
        lst=[]
        path = path.split("/")
        """ 
        "home" → True
        "abc123" → False
        "my-folder" → False
        Instead, use i != "" and i != "." and i != ".." """
        for i in path:
            if i == "" or i == ".":
                continue
            elif i=="..":
                if len(lst)>0:
                    lst.pop()
            else:
                lst.append(i)
        
        return "/" + str("/".join(lst))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna