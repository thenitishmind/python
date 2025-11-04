"""
Day 58: Lowest Common Ancestor
Program: Find lowest common ancestor of two nodes in BST
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def lca_bst(root, p, q):
    if not root:
        return None
    
    if root.val > p.val and root.val > q.val:
        return lca_bst(root.left, p, q)
    elif root.val < p.val and root.val < q.val:
        return lca_bst(root.right, p, q)
    else:
        return root

def lca_binary_tree(root, p, q):
    if not root or root == p or root == q:
        return root
    
    left = lca_binary_tree(root.left, p, q)
    right = lca_binary_tree(root.right, p, q)
    
    if left and right:
        return root
    return left or right

if __name__ == "__main__":
    root = TreeNode(6)
    root.left = TreeNode(2)
    root.right = TreeNode(8)
    root.left.left = TreeNode(0)
    root.left.right = TreeNode(4)
    root.right.left = TreeNode(7)
    root.right.right = TreeNode(9)
    
    p = root.left
    q = root.right
    lca = lca_bst(root, p, q)
    print(f"LCA of {p.val} and {q.val}: {lca.val if lca else None}")

