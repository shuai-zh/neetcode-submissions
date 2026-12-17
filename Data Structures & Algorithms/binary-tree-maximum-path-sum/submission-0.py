# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = -1e9

        def dfs(node):
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)
            
            cur = node.val
            if left > 0:
                cur += left
            if right >0:
                cur += right
            self.res = max(self.res, cur)
            return node.val + max(left,right,0)
        dfs(root)
        return self.res   


