# Q3) Given a pointer to the head node of a linked list, print each node's data element, one per
# line. If the head pointer is null (indicating the list is empty), there is nothing to print.
# Function Description
# Complete the printLinkedList function in the editor below.
# printLinkedList has the following parameter(s):
# SinglyLinkedListNode head: a reference to the head of the list
# Print For each node, print its data value on a new line
class Node:
    def __init__(self,val):      # Creating a Linked list node
        self.data = val
        self.next = None
class Linked:
    def __init__(self):          # Creating Linked list 
        self.head = None
    def append(self,val):
        newnode = Node(val)     # Append function
        if not self.head :
            self.head = newnode
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = newnode
    def show(self):             # print Function in the linked list itself 
        temp = self.head
        while temp:
            print(temp.data,end = "->")
            temp = temp.next
def printLinkedList(head):    # Separate function which takes head pointer as inout and prints 
    
    temp = head
    if temp == None:
        print("Nothing to print ")
        return 
    while temp:
        print(temp.data)
        temp = temp.next
ll = Linked()
ll.append(2)
ll.append(56)
ll.append(42)
ll.append(24)
ll.append(98)
ll.append(10)
l2 = Linked()
printLinkedList(ll.head)
print("If list is empty")
printLinkedList(l2.head)