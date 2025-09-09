
# Q6) Given the pointer to the head node of a linked list, change the next pointers of the nodes so
# that their order is reversed. The head pointer given may be null meaning that the initial list is
# empty.
# Example
# head references the list 1→2→3→NULL
# Manipulate the next pointers of each node in place and return head, now referencing the
# head of the list 3→2→1→ NULL.
# Function Description
# Complete the reverse function in the editor below.
# reverse has the following parameter:
# • SinglyLinkedListNode pointer head: a reference to the head of a list
# Returns
# • SinglyLinkedListNode pointer: a reference to the head of the reversed list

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
        print(None)
def ReverseLink(head):        #Revsrsing the linkd list 
    prev = None
    current = head
    while current:
        next_node = current.next  
        current.next = prev       
        prev = current            
        current = next_node       
    return prev  # New head of the reversed list

ll = Linked()
ll.append(2)
ll.append(56)
ll.append(42)
ll.append(24)
ll.append(98)
ll.append(10)
print("Before Reversing :")
ll.show()
ll.head = ReverseLink(ll.head)
print("After Reversing :")
ll.show()
