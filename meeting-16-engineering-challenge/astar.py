from pathlib import Path
import heapq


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
# MANHATTAN DISTANCE HEURISTIC
# ==========================================

def manhattan_distance(vertex, goal):
    row1, col1 = vertex
    row2, col2 = goal

    return abs(row1 - row2) + abs(col1 - col2)


# ==========================================
# A* SEARCH
# ==========================================

def astar(maze, start, goal):

    # Priority queue: lowest f-score is removed first
    to_explore = []

    # g(n): Actual cost from start to each location
    g_score = {start: 0}

    # Track how each location was reached
    parents = {start: None}

    # Track locations already fully explored
    explored_set = set()

    # Count explored nodes
    explored = 0

    # Initial priority is the heuristic from start
    start_priority = manhattan_distance(start, goal)

    heapq.heappush(
        to_explore,
        (start_priority, 0, start)
    )

    while to_explore:

        # Remove location with lowest estimated total cost
        priority, current_cost, vertex = heapq.heappop(
            to_explore
        )

        # Ignore outdated entries if a better route was found
        if current_cost != g_score[vertex]:
            continue

        # Skip locations already processed
        if vertex in explored_set:
            continue

        explored_set.add(vertex)
        explored += 1

        print(
            "Visiting:", vertex,
            "g =", current_cost,
            "h =", manhattan_distance(vertex, goal),
            "f =", priority
        )

        # Check whether we reached the goal
        if vertex == goal:
            path = reconstruct_path(parents, goal)
            return path, explored

        # Explore neighboring cells
        for neighbor in get_neighbors(maze, vertex):

            # Each movement costs 1
            new_cost = current_cost + 1

            # Only update when we find a better route
            if new_cost < g_score.get(
                neighbor, float("inf")
            ):

                g_score[neighbor] = new_cost
                parents[neighbor] = vertex

                # Manhattan estimate to the goal
                h = manhattan_distance(neighbor, goal)

                # A* priority
                f = new_cost + h

                heapq.heappush(
                    to_explore,
                    (f, new_cost, neighbor)
                )

    # No route exists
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

    print("\nA* SEARCH")

    path, explored = astar(maze, start, goal)

    if path is not None:

        print("\nA* Shortest Path:")
        display_path(maze, path)

        print("\nResults")
        print("-------------------------")
        print("Moves:", len(path) - 1)
        print("Nodes explored:", explored)

    else:
        print("\nNo path found.")
        print("Nodes explored:", explored)


if __name__ == "__main__":
    main()
