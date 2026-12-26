# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        def reverse (head):
            prev=None
            curr=head

            while curr :
                next_node=curr.next
                curr.next=prev
                prev=curr
                curr=next_node
            
            return prev

        head=reverse(head)

        current=head
        max_val=current.val

        while current and current.next:
            if current.next.val<current.val:
                current.next=current.next.next
            else:
                current=current.next
                max_val=max(max_val,current.val)

        return reverse(head)
            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna