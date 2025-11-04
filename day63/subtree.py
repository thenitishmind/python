"""
Day 63: Subtree of Another Tree
Program: Check if one tree is subtree of another
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_subtree(root, sub_root):
    if not sub_root:
        return True
    if not root:
        return False
    
    if is_same_tree(root, sub_root):
        return True
    
    return is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)

def is_same_tree(p, q):
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)

if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(4)
    root.right = TreeNode(5)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(2)
    
    sub_root = TreeNode(4)
    sub_root.left = TreeNode(1)
    sub_root.right = TreeNode(2)
    
    print(f"Is subtree: {is_subtree(root, sub_root)}")

