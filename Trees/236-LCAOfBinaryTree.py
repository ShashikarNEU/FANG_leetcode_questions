# https://www.youtube.com/watch?v=_-QHfMDde90

# Here we follow a recursive dfs in the BT. when we encounter p and q, return it
# while retuning, if we get non none value and none value from left and right rec calls
# just return non none value above. eventually, we will receive p and q on left and right for a node.
# return that node(This is your answer)

# we return the non-null value because after finding p or q, we have to peserve/return it before. 
# Case1: if p is found, not q, return p up
# Case2: if q is found, not p, return q up
# Case3: if p and q is found, then root is the answer, return it up[this will lead to case1 or 2 recursively and we will get root as the answer]

# Do a dry run with example to understand this!!
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root:
            return None
        
        # This step is where it finds p or q then , we propagate this up
        if root.val == p.val or root.val == q.val:
            return root
        
        left_node = self.lowestCommonAncestor(root.left, p, q)
        right_node = self.lowestCommonAncestor(root.right, p, q)

        if not left_node and right_node:
            return right_node
        elif left_node and not right_node:
            return left_node
        elif left_node and right_node:
            return root
        else:
            return None