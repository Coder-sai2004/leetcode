# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        res = {}

        def order(root):
            if root is None:
                return

            order(root.left)
            order(root.right)


            if root.left is None or root.right is None:
                if root.left is None and root.right is None:
                    res[root.val] = res.get(root.val,0) + 1
                
                elif root.left is None:
                    root.val += root.right.val
                    res[root.val] = res.get(root.val,0) + 1

                else:
                    root.val += root.left.val
                    res[root.val] = res.get(root.val,0) + 1

            else:
                root.val += (root.left.val + root.right.val)
                res[root.val] = res.get(root.val,0) + 1

        order(root)
        m = max(res.values())
        result = []

        for k,v in res.items():
            if v == m:
                result.append(k)

        return result