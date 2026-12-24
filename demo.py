"""A deterministic, offline grid world. Coordinates are (row, column)."""

GRID = ("S..#..", ".#.#..", "...#..", ".#...G")
MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
ROUTE = "DDRRDRRR"


def step(position: tuple[int, int], command: str) -> tuple[int, int]:
    if command not in MOVES:
        raise ValueError("Use U, D, L or R.")
    dr, dc = MOVES[command]
    r, c = position[0] + dr, position[1] + dc
    if 0 <= r < len(GRID) and 0 <= c < len(GRID[0]) and GRID[r][c] != "#":
        return r, c
    return position


def simulate(commands: str) -> list[tuple[int, int]]:
    path = [(0, 0)]
    for command in commands:
        path.append(step(path[-1], command))
    return path


if __name__ == "__main__":
    path = simulate(ROUTE)
    print("Simulation | scripted route:", ROUTE)
    for r, row in enumerate(GRID):
        print(" ".join("*" if (r, c) in path and cell == "." else cell
                       for c, cell in enumerate(row)))
    r, c = path[-1]
    print(f"Steps: {len(path)-1} | Reached goal: {GRID[r][c] == 'G'}")
