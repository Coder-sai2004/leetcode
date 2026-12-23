# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        a = -1
        b = -1

        if p.val < q.val:
            a = p.val
            b = q.val
        else:
            a = q.val
            b = p.val

        while root:
            if root.val != a and root.val != b:

                if a < root.val and b > root.val:
                    return root
                
                elif a < root.val and b < root.val:
                    root = root.left
                
                else:
                    root = root.right
            elif root.val == a or root.val == b:
                return root

        return None