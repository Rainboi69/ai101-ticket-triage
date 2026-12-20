
from collections import deque


# Define the maze
maze = [
    ["S", ".", "."],
    ["#", "#", "."],
    [".", ".", "G"]
]


# Find valid neighboring positions
def neighbors(maze, state):
    rows = len(maze)
    cols = len(maze[0])

    row, col = state

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    result = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < rows and 0 <= new_col < cols:
            if maze[new_row][new_col] != "#":
                result.append((new_row, new_col))

    return result


# Breadth-First Search
def bfs(maze, start, goal):
    frontier = deque([start])
    visited = {start}
    parent = {start: None}

    explored_count = 0
    max_frontier_size = 1

    while frontier:
        current = frontier.popleft()
        explored_count += 1

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path, explored_count, max_frontier_size

        for neighbor in neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                frontier.append(neighbor)

        max_frontier_size = max(
            max_frontier_size, len(frontier)
        )

    return None, explored_count, max_frontier_size


# Depth-First Search
def dfs(maze, start, goal):
    frontier = [start]
    visited = {start}
    parent = {start: None}

    explored_count = 0
    max_frontier_size = 1

    while frontier:
        current = frontier.pop()
        explored_count += 1

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path, explored_count, max_frontier_size

        for neighbor in neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                frontier.append(neighbor)

        max_frontier_size = max(
            max_frontier_size, len(frontier)
        )

    return None, explored_count, max_frontier_size


# Run the search tests
if __name__ == "__main__":

    start = (0, 0)
    goal = (2, 2)

    print("Maze:")
    for row in maze:
        print(row)

    print("\nBFS Results:")
    bfs_path, bfs_explored, bfs_frontier = bfs(
        maze, start, goal
    )

    print("BFS path:", bfs_path)
    print("BFS moves:", len(bfs_path) - 1 if bfs_path else "No path")
    print("BFS states explored:", bfs_explored)
    print("BFS maximum frontier size:", bfs_frontier)

    print("\nDFS Results:")
    dfs_path, dfs_explored, dfs_frontier = dfs(
        maze, start, goal
    )

    print("DFS path:", dfs_path)
    print("DFS moves:", len(dfs_path) - 1 if dfs_path else "No path")
    print("DFS states explored:", dfs_explored)
    print("DFS maximum frontier size:", dfs_frontier)
