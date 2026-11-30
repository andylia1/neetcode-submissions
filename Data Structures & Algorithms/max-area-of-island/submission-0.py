class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = 0
        visited = set()

        def bfs(r, c):
            q = deque()
            q.append((r,c))
            visited.add((r, c))
            d = [(-1, 0), (1, 0), (0, 1), (0, -1)]
            count = 1
            
            while q:
                row, col = q.popleft()
                for r_shift, c_shift in d:
                    new_row, new_col = row + r_shift, col + c_shift
                    if new_row in range(len(grid)) and new_col in range(len(grid[0])) and (new_row, new_col) not in visited and grid[new_row][new_col] == 1:
                        q.append((new_row, new_col))
                        visited.add((new_row, new_col))
                        count += 1
            
            return count



        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1 and (row, col) not in visited:
                    area = max(area, bfs(row, col))

        return area