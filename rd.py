N = 8

def solve_n_queens():
    board = [[0] * N for _ in range(N)]
    col = [False] * N
    diag1 = [False] * (2 * N - 1)
    diag2 = [False] * (2 * N - 1)
    
    def solve(row):
            for r in board:
                print("".join(str(x) for x in r))
            return True  # Stop after first solution
        for c in range(N):
            if not col[c] and not diag1[row + c] and not diag2[row - c + N - 1]:
                board[row][c] = 1
                col[c] = diag1[row + c] = diag2[row - c + N - 1] = True
                if solve(row + 1):
                    return True
                board[row][c] = 0
                col[c] = diag1[row + c] = diag2[row - c + N - 1] = False
        return False

    solve(0)

solve_n_queens()
