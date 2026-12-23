# Shortest path -> Think of BFS not DFS(backtracking, expensive)
# Apply normal matrix BFS with dist, when it reaches (n-1,n-1) first that's the shortest path
# return dist there. else return -1

from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])
        directions = [[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,-1],[1,-1],[-1,1]]

        queue = deque()
        visited = set()

        if grid[0][0] == 1:
            return -1
        
        # row, col, dist
        queue.append((0,0,1))

        while queue:
            row, col, dist = queue.popleft()

            if row == ROW-1 and col == COL-1:
                return dist

            for r,c in directions:
                nr, nc = row+r, col+c

                if nr < 0 or nc < 0 or nr >= ROW or nc >= COL or (nr,nc) in visited or grid[nr][nc] == 1:
                    continue
                
                visited.add((nr,nc))
                queue.append((nr,nc,dist+1))
        
        return -1

# Follow Up: if you want the path also, use hashmap and record hashmap[node] = parent, take only the first value.
# then, go from rol-1, col-1 to 0,0 whose parents is None then reverse the path arr

def shortestPathCoordinates(grid: list[list[int]]) -> list[tuple[int, int]]:
    ROW = len(grid)
    COL = len(grid[0])
    if grid[0][0] == 1 or grid[ROW - 1][COL - 1] == 1:
        return []

    directions = [
        (1, 0), (0, 1), (-1, 0), (0, -1),
        (1, 1), (-1, 1), (1, -1), (-1, -1),
    ]
    queue = deque([(0, 0)])
    parent: dict[tuple[int, int], tuple[int, int] | None] = {(0, 0): None}

    while queue:
        row, col = queue.popleft()

        if row == ROW - 1 and col == COL - 1:
            path: list[tuple[int, int]] = []
            curr: tuple[int, int] | None = (row, col)
            while curr is not None:
                path.append(curr)
                curr = parent[curr]
            path.reverse()
            return path

        for dr, dc in directions:
            new_r, new_c = row + dr, col + dc
            if (
                0 <= new_r < ROW
                and 0 <= new_c < COL
                and (new_r, new_c) not in parent
                and grid[new_r][new_c] == 0
            ):
                parent[(new_r, new_c)] = (row, col)
                queue.append((new_r, new_c))

    return []



        