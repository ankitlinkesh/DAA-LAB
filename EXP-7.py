# N-Queens Problem using Backtracking

# Check whether a queen can be placed safely
def is_safe(board, row, col):

    # Compare with queens placed in previous rows
    for prev_row in range(row):

        placed_col = board[prev_row]

        # Check if another queen is in the same column
        if placed_col == col:
            return False

        # Check if another queen is on the same diagonal
        if abs(prev_row - row) == abs(placed_col - col):
            return False

    return True


# Function to find all possible solutions
def solve_n_queens(n):

    # board[row] stores the column where the queen is placed
    board = [-1] * n

    # Store all valid solutions
    solutions = []

    # Count the number of backtracking steps
    backtrack_count = [0]

    # Recursive function to place queens row by row
    def backtrack(row):

        # If all queens are placed, save the solution
        if row == n:
            solutions.append(board[:])
            return

        # Try placing the queen in every column
        for col in range(n):

            if is_safe(board, row, col):

                # Place the queen
                board[row] = col

                # Move to the next row
                backtrack(row + 1)

                # Remove the queen (Backtrack)
                board[row] = -1
                backtrack_count[0] += 1

    backtrack(0)

    return solutions, backtrack_count[0]


# Display the chessboard
def display_board(solution, n):

    print("  +" + "---+" * n)

    for row in range(n):

        print("  |", end="")

        for col in range(n):

            if solution[row] == col:
                print(" Q |", end="")
            else:
                print(" . |", end="")

        print()
        print("  +" + "---+" * n)


# Test the program for different board sizes
for n in [4, 6, 8]:

    solutions, backtracks = solve_n_queens(n)

    print(f"\nN = {n}")
    print(f"Number of solutions : {len(solutions)}")
    print(f"Backtracking steps  : {backtracks}")

    # Show all solutions only for 4-Queens
    if n == 4:

        print("\nAll Possible Solutions:\n")

        for i, solution in enumerate(solutions, 1):

            print(f"Solution {i}: {solution}")
            display_board(solution, n)