# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    # def hasCycle(self, head: Optional[ListNode]) -> bool:
    #     current = head
    #     lst=[]

    #     while current is not None:
    #         # if current.val not in lst: 
    #         """ 
    #         Node A (3) → Node B (2) → Node C (3) → Node D (4) → None
    #         Node A and Node C have the same value.
    #         But Node A and Node C are different objects.
            
    #         Time Complexity: O(n²)
    #         Because current not in lst searches the list every time.
    #         Space: O(n)
    #         """

    #         if current not in lst:
    #             lst.append(current)
    #             current=current.next
    #         else:
    #             return True
    #     return False
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        # Time: O(n), Space: O(1)

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow==fast:
                return True
        
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna