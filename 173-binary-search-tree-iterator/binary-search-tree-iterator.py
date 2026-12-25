# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        temp = root
        res = []
        
        def order(root):
            if root is None:
                return 
            order(root.left)
            res.append(root.val)
            order(root.right)

        order(root)

        self.arr = res
        self.idx = -1

    def next(self) -> int:
        self.idx += 1
        if self.idx < len(self.arr):
            return self.arr[self.idx]

    def hasNext(self) -> bool:
        if self.idx + 1 < len(self.arr):
            return True
        return False
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()