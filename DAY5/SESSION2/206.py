class Node:
    def __init__(self, val,next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head):

        prev = None
        curr = head

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev
f = Solution()
head=[1,2,3,4,5]
result = f.reverseList(head)

# Print linked list
while result:
    print(result.val, end=" ")
    result = result.next