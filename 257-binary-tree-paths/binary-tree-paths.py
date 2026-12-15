# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res = []

        def check(root,res,temp):
            if root is None:
                return
    
            temp.append(root.val)
    
            if root.left is None and root.right is None:
                res.append(temp.copy())
    
            check(root.left,res,temp)
            check(root.right,res,temp)
            temp.pop()

        check(root,res,[])
        
        result = ["->".join(map(str, path)) for path in res]
        return result