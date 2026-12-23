# Logic
# Same pattern as rotting oranges, lv order( BFS + Enqueue None)
# Create a undirected adj list from the tree and do BFS pattern

# Definition for a binary tree node.
from collections import defaultdict, deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        adj_list = defaultdict(list)

        # Undirected Graph
        def create_graph(root):
            if not root:
                return None
            
            left_node = create_graph(root.left)
            right_node = create_graph(root.right)

            if left_node:
                adj_list[root.val].append(left_node.val)
                adj_list[left_node.val].append(root.val)
            
            if right_node:
                adj_list[root.val].append(right_node.val)
                adj_list[right_node.val].append(root.val)
            
            return root
        
        create_graph(root)
        queue = deque()
        visited = set()
        queue.append(start)
        visited.add(start)

        queue.append(None)
        time = 0
       

        while queue:
            node = queue.popleft()

            if not node:
                if queue:
                    queue.append(None)
                    time+=1
                
            else:
                neighbours = adj_list[node]
                for neighbour in neighbours:
                    if neighbour in visited:
                        continue
                    visited.add(neighbour)
                    queue.append(neighbour)
        
        return time
        

        