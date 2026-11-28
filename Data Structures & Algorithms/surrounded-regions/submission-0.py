class Solution:
    def solve(self, board: List[List[str]]) -> None:

        ROWS, COLS = len(board), len(board[0])

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        visited = [[0] * COLS for _ in range(ROWS)]

        def dfs(pos):
            r, c = pos
            if visited[r][c] == 1 or board[r][c] == 'X':
                return
            visited[r][c] = 1
            for dr, dc in directions:
                row = r + dr
                col = c + dc
                if 0 <= row < ROWS and 0 <= col < COLS:
                    dfs((row, col))

        for row in range(ROWS):
            for col in range(COLS):
                if (row == 0 or row == ROWS - 1 or col == 0 or col == COLS - 1) and board[row][col] == 'O':
                    dfs((row, col))
                
        for row in range(ROWS):
            for col in range(COLS):
                if visited[row][col] == 0:
                    board[row][col] = 'X'
                    