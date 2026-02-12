class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


n4 = Node(4)
n3 = Node(3, n4)
n2 = Node(5, n3)
n1 = Node(1, n2)
        

def is_sorted(head):

    if head.next is None:
        return True

    if head.val < head.next.val:
        return is_sorted(head.next)
    else:
        return False
    

print(is_sorted(n1))