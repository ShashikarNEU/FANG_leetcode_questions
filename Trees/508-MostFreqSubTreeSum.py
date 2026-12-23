# Definition for a binary tree node.
from collections import defaultdict
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        hashMap = defaultdict(int)
        def freq_sum(root):
            if not root:
                return 0
            
            sum_node = root.val + freq_sum(root.left) + freq_sum(root.right)

            hashMap[sum_node]+=1
            return sum_node
        
        freq_sum(root)
        max_count = max(hashMap.values())
        res = []
        for sum_node, count in hashMap.items():
            if count == max_count:
                res.append(sum_node)
        
        return res



        