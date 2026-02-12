class Node:
    def __init__(self, value):
        self.value = value
        self.next = None



a = Node(10)

b = Node(20)

c = Node(30)


a.next = b

b.next = c


def reverse_liked_list(head):
    prev = None
    current = head
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node


    return prev
     



current = reverse_liked_list(a)

while current:
    print(current.value)
    current = current.next