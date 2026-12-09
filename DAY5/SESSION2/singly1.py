
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
def insert(head,data):
        newNode=Node(data)
        if head is None:
            head=newNode
            return newNode
        temp=head
        while temp.next:
            temp=temp.next
        temp.next=newNode
        return head
def reverse(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    return prev
def swap(head,a,b):
    if a==b:
        return head
    nodeA=None
    nodeB=None
    while temp:
        if temp.data==a:
            nodeA=temp
        if temp.data==b:
            nodeB=temp
        temp=temp.next
    if nodeA and nodeB:
        nodeA.data,nodeB.data=nodeB.data,nodeA.data
    return head
