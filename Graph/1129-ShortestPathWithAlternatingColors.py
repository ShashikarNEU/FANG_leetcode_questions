# Logic
# Good question with some tricks
# BFS - shortest path
# Have two adj lists, red and blue and do BFS with states (node, state, path)
# have a state as 0, 1, -1
# 0 is starting state, 1 is red, -1 is blue
# we can access red adj list if state is 0 or -1 and blue adj list if state is 0 or 1
# For visited logic, since there are multiple edges, we put (node, state) i visited instead of just node
# We do this even when we visit the 0th node
# and do res[node] == -1 then update distance because BFS shortest path, take only first write
# time complexity : O(V+E)
# Space complexity : O(V+E)

# Video - https://www.youtube.com/watch?v=69rcy6lb-HQ

from collections import defaultdict, deque
class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        red_adj_list = defaultdict(list)
        blue_adj_list = defaultdict(list)

        for u,v in redEdges:
            red_adj_list[u].append(v)
        
        for u,v in blueEdges:
            blue_adj_list[u].append(v)
        
        queue = deque()
        res = [-1]*(n)

        visited = set()

        queue.append((0,0,0)) # Node, Starting state(0 start, 1 red, -1 blue), path

        while queue:
            node, state, path = queue.popleft()

            # shortest dis first so, take only first write
            if res[node] == -1:
                res[node] = path

            # Do the red adj list(paths can't be the same color) if state is 0 or 1
            if state != 1:
                if node in red_adj_list:
                    neighbours = red_adj_list[node]
                    for neighbour in neighbours:
                        if (neighbour, 1) in visited:
                            continue
                        
                        visited.add((neighbour, 1))
                        queue.append((neighbour, 1, path+1))
            
            # Do the blue adj list if state is 0 or -1
            if state != -1:
                if node in blue_adj_list:
                    neighbours = blue_adj_list[node]
                    for neighbour in neighbours:
                        if (neighbour, -1) in visited:
                            continue
                        
                        visited.add((neighbour, -1))
                        queue.append((neighbour, -1, path+1))
        
        return res


