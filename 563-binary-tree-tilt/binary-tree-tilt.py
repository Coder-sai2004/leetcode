# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        ans = []

        def order(root):
            if root is None:
                return

            order(root.left)
            order(root.right)

            if root.left is not None or root.right is not None:
                left = root.left
                right = root.right

                if root.left and root.right:
                    root.val += (left.val + right.val)
                    ans.append(abs(left.val - right.val))

                elif root.left:
                    root.val += left.val
                    ans.append(abs(left.val))

                else:
                    root.val += right.val
                    ans.append(abs(right.val))

        order(root)
        return sum(ans)