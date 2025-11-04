"""
Day 61: Delete Node in BST
Program: Delete a node from binary search tree
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def delete_node(root, key):
    if not root:
        return None
    
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        if not root.left:
            return root.right
        if not root.right:
            return root.left
        
        min_node = find_min(root.right)
        root.val = min_node.val
        root.right = delete_node(root.right, min_node.val)
    
    return root

def find_min(node):
    while node.left:
        node = node.left
    return node

def inorder_traversal(root):
    if not root:
        return []
    return inorder_traversal(root.left) + [root.val] + inorder_traversal(root.right)

if __name__ == "__main__":
    root = TreeNode(5)
    root.left = TreeNode(3)
    root.right = TreeNode(6)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(4)
    root.right.right = TreeNode(7)
    
    print(f"Before: {inorder_traversal(root)}")
    root = delete_node(root, 3)
    print(f"After deleting 3: {inorder_traversal(root)}")

