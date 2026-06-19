l1 = [4, 5, 3, 7, 6]

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def createList(lst):
    head = None

    for i in lst:
        newNode = Node(i)

        if head is None:
            head = newNode
        else:
            temp = head
            while temp.next:
                temp = temp.next
            temp.next = newNode

    return head

head = createList(l1)

