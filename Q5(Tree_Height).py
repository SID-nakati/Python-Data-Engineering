# Q5) Complete the getHeight or height function . It must return the height of a binary tree as an
# integer. getHeight or height has the following parameter(s):
# • root: a reference to the root of a binary tree.
class Node:
    def __init__(self, key):        # Tree Node 

        self.key = key
        self.left = None
        self.right = None
def getHeight(root):
    if root is None:
        return 0
    left_height = getHeight(root.left)
    right_height = getHeight(root.right)
    return 1 + max(left_height, right_height)



root = Node(10)                     # Creating Sample tree to Test
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)
root.right.left = Node(60)
root.right.right = Node(70)
print("Height of the tree is =",getHeight(root))