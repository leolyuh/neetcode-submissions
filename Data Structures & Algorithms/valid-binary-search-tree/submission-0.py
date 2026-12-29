# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def ValidST(node, left, right):
            if not node:
                return True

            if not (left < node.val < right):
                return False

            return ValidST(node.left, left, node.val) and ValidST(node.right, node.val, right)

        return ValidST(root, float('-inf'), float('inf'))