class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def bfs(r, c):
            q = deque()
            q.append((r,c))
            visited.add((r,c))
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            while q:
                row, col = q.popleft()
                for direction in directions:
                    row2, col2 = direction
                    new_row, new_col = row2 + row, col2 + col
                    if (new_row in range(len(grid)) and new_col in range(len(grid[0])) 
                    and grid[new_row][new_col] == '1' and (new_row, new_col) not in visited):
                        q.append((new_row, new_col))
                        visited.add((new_row, new_col))


        # classic approach is to just run bfs for each position in the grid. and find
        count = 0
        visited = set()


        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == '1' and (row,col) not in visited:
                    bfs(row, col)
                    count += 1


        return count