"""
Day 65: Binary Tree Maximum Path Sum
Program: Find maximum path sum in binary tree
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_path_sum(root):
    max_sum = [float('-inf')]
    
    def max_gain(node):
        if not node:
            return 0
        
        left_gain = max(max_gain(node.left), 0)
        right_gain = max(max_gain(node.right), 0)
        
        current_path = node.val + left_gain + right_gain
        max_sum[0] = max(max_sum[0], current_path)
        
        return node.val + max(left_gain, right_gain)
    
    max_gain(root)
    return max_sum[0]

if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    
    print(f"Maximum path sum: {max_path_sum(root)}")

