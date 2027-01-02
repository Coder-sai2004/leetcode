# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def smallestFromLeaf(self, root: TreeNode | None) -> str:
        res = []

        def order(root,temp):
            if root is None:
                return

            temp += chr(root.val + 97)
            
            if root.left is None and root.right is None:
                res.append(temp[::-1])

            order(root.left,temp)
            order(root.right,temp)
        
        order(root,"")
        return min(res)