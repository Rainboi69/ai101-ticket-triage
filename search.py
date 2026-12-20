# Define a small maze
maze = [
    ["S", ".", "."],
    ["#", "#", "."],
    [".", ".", "G"]
]


# Print the maze
for row in maze:
    print(" ".join(row))
    
def neighbors(maze, state):
    row, col = state

# Check directions in this order: up, down, left, right
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    valid_neighbors = []

    for row_change, col_change in directions:
        new_row = row + row_change
        new_col = col + col_change

        # Check that the new position is inside the maze
        if 0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]):

            # Check that the position is not a wall
            if maze[new_row][new_col] != "#":
                valid_neighbors.append((new_row, new_col))

    return valid_neighbors
    
    
print("Neighbors from (0, 0):", neighbors(maze, (0, 0)))
print("Neighbors from (2, 2):", neighbors(maze, (2, 2)))