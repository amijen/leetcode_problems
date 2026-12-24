class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        out = [0]
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    nbre = 0
                    stack = [(r,c)]
                    while stack : 
                        x, y = stack.pop()
                        if x < 0 or x >= rows or y < 0 or y >= cols or grid[x][y] == 0: continue
                        grid[x][y] = 0
                        nbre += 1 
                        stack.append((x+1, y))
                        stack.append((x-1, y))
                        stack.append((x, y+1))
                        stack.append((x, y-1))
                    out.append(nbre)
        return max(out)