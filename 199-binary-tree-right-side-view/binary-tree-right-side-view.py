# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        res = []

        def order(root,res,level):
            if root is None:
                return

            if level >= len(res):
                res.append([])

            if len(res[level]) == 0:
                res[level].append(root.val)
            else:
                res[level][0] = root.val

            order(root.left,res,level + 1)
            order(root.right,res,level + 1)

        order(root,res,0)
        
        ans = [val for sub in res for val in sub]
        return ans