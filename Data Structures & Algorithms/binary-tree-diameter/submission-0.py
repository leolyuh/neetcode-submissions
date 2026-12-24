# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        #recusion on left/right nodes of a given node
        def dfs(node):
            if not node:
                return 0

            dfsleft = dfs(node.left)
            dfsright = dfs(node.right)
            self.res = max(self.res, dfsleft + dfsright)

            return 1 + max(dfsleft, dfsright)

        dfs(root)
        return self.res