# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []
        
        def levelorder(root,res,level):
            if root is None:
                return

            if level >= len(res):
                res.append([])

            res[level].append(root.val)

            levelorder(root.left,res,level + 1)
            levelorder(root.right,res,level + 1)
        
        levelorder(root,res,0)
        
        for i in range(len(res)):
            if i % 2 != 0:
                res[i] = res[i][::-1]
        
        return res