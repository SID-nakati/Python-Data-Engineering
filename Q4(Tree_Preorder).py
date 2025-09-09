
# Q4) Complete the PreOrder function, which has 1 parameter: a pointer to the root of a binary
# tree. It must print the values in the tree's preorder traversal as a single line of spaceseparated values
class Node:
    def __init__(self, key):        # Tree Node 
        self.key = key
        self.left = None
        self.right = None

def preorder(root):
    if root:
        print(root.key, end=" ") 
        preorder(root.left)        
        preorder(root.right) 

# Create sample tree
root = Node(10)                     
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)
root.right.left = Node(60)
root.right.right = Node(70)

print("Preorder Traversal:")
preorder(root)



 
 