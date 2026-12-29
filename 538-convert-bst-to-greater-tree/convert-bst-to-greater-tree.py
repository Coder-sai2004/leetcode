# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        node1 = root
        node2 = root

        # Calculate the sum of all nodes in the tree
        def calculate_sum(node):
            if node is None:
                return 0

            return node.val + calculate_sum(node.left) + calculate_sum(node.right)

        total_sum = calculate_sum(node1)
        current_sum = 0

        # Update each node using the sum of previously visited nodes
        def update_tree(node, current_sum, total_sum):
            if node is None:
                return current_sum

            current_sum = update_tree(node.left, current_sum, total_sum)

            new_value = total_sum - current_sum
            current_sum += node.val
            node.val = new_value

            current_sum = update_tree(node.right, current_sum, total_sum)

            return current_sum

        update_tree(node2, current_sum, total_sum)

        return root