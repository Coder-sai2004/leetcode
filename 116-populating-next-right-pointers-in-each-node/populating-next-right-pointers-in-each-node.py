"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""
class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        temp = root
        
        def order(temp,res,level):
            if temp is None:
                return 

            if level >= len(res):
                res.append([])

            if res[level]:
                res[level][-1].next = temp
            res[level].append(temp)
            
            order(temp.left,res,level + 1)
            order(temp.right,res,level + 1)

        order(temp,[],0)
        return root