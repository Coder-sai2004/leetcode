# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insert(self,root,val):
        if root is None:
            return TreeNode(val)

        if val < root.val:
            root.left = self.insert(root.left,val)
        else:
            root.right = self.insert(root.right,val)

        return root
        
    def add(self,root,res,idx):
        if idx == len(res):
            return root

        root = self.insert(root,res[idx])

        return self.add(root,res,idx + 1)

    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        root = None
        root = self.add(root,preorder,0)
        return root