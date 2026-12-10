
from pathlib import Path
from collections import deque


# ==========================================
# MAZE LOADING
# ==========================================

def load_maze(filename):
    with open(filename, "r", encoding="utf-8") as file:
        maze = [
            list(line.strip())
            for line in file
            if line.strip()
        ]
    return maze


def find_position(maze, symbol):
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if maze[row][col] == symbol:
                return (row, col)
    return None


# ==========================================
# GRAPH NEIGHBORS
# ==========================================

def get_neighbors(maze, vertex):
    row, col = vertex

    directions = [
        (-1, 0),  # Up
        (0, 1),   # Right
        (1, 0),   # Down
        (0, -1)   # Left
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < len(maze):
            if 0 <= new_col < len(maze[new_row]):
                if maze[new_row][new_col] != "#":
                    neighbors.append((new_row, new_col))

    return neighbors


# ==========================================
# PATH RECONSTRUCTION
# ==========================================

def reconstruct_path(parents, goal):
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parents[current]

    path.reverse()
    return path


# ==========================================
# BREADTH-FIRST SEARCH
# ==========================================

def bfs(maze, start, goal):

    # BFS uses a queue instead of a stack
    queue = deque([start])

    # Mark nodes when added to the queue
    discovered = {start}

    # Track how each node was reached
    parents = {start: None}

    # Count explored nodes
    explored = 0

    while queue:

        # FIFO: Remove the oldest node
        vertex = queue.popleft()

        explored += 1
        print("Visiting:", vertex)

        # Check whether we reached the goal
        if vertex == goal:
            path = reconstruct_path(parents, goal)
            return path, explored

        # Explore neighboring cells
        for neighbor in get_neighbors(maze, vertex):

            if neighbor not in discovered:

                # Mark discovered immediately
                discovered.add(neighbor)

                # Record how we reached this cell
                parents[neighbor] = vertex

                # Add to the back of the queue
                queue.append(neighbor)

    # No path exists
    return None, explored


# ==========================================
# MAZE VISUALIZATION
# ==========================================

def display_path(maze, path):
    display = [row.copy() for row in maze]

    if path is not None:
        for row, col in path:
            if display[row][col] not in ("S", "G"):
                display[row][col] = "*"

    for row in display:
        print("".join(row))


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    filename = "maze_05_large.txt"

    # Alternative repository-relative path:
    #
    # filename = (
    #     Path(__file__).resolve().parent.parent
    #     / "data"
    #     / "mazes"
    #     / "maze_05_large.txt"
    # )

    maze = load_maze(filename)

    start = find_position(maze, "S")
    goal = find_position(maze, "G")

    if start is None or goal is None:
        raise ValueError("Maze must contain S and G")

    print("Start:", start)
    print("Goal:", goal)

    print("\nBREADTH-FIRST SEARCH")

    path, explored = bfs(maze, start, goal)

    if path is not None:

        print("\nBFS Shortest Path:")
        display_path(maze, path)

        print("\nResults")
        print("-------------------------")
        print("Moves:", len(path) - 1)
        print("Nodes explored:", explored)
        print("Nodes discovered:", explored if not path else
              "See note below")

    else:
        print("\nNo path found.")
        print("Nodes explored:", explored)


if __name__ == "__main__":
    main()
