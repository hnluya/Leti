class TreeNode:
  def __init__(self, key=None, left=None, right=None):
    self.key = key
    self.left = left
    self.right = right

x = TreeNode(15)
x.left = TreeNode(10)
x.right = TreeNode(20)
x.left.left = TreeNode(8)
x.left.right = TreeNode(12)
x.right.left = TreeNode(16)
x.right.right = TreeNode(25)

def suka(root):
    if root is not None:
        root.left , root.right = suka(root.right) , suka(root.left)
    return root




y=x.left.left

def print_tree(root, level=0, prefix="Root: "):
  if root is not None:
    if root.right == y:
      print_tree(root.right, level + 1, "R--- ")
    else: print_tree(root.left, level + 1, "L--- ")
    print(" " * (level * 4) + prefix + str(root.key))


print(y.key)
print_tree(x)

