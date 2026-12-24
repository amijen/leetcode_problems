class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        islands = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    stack = [(r,c)]
                    while(stack):
                        x, y = stack.pop()
                        if x < 0 or x >= rows or y < 0 or y >= cols or grid[x][y] == "0":
                            continue
                        # mark visited 
                        grid[x][y] = "0"
                        # explore neighbords
                        stack.append((x+1, y))
                        stack.append((x-1, y))
                        stack.append((x, y+1))
                        stack.append((x, y-1))

        return islands