import random
from static_ugv import astar

def run_dynamic():
    size = 20
    grid = [[0]*size for _ in range(size)]

    print("\nEnter Start Coordinates (0–19):")
    sx = int(input("Start X: "))
    sy = int(input("Start Y: "))

    print("\nEnter Goal Coordinates (0–19):")
    gx = int(input("Goal X: "))
    gy = int(input("Goal Y: "))

    current = (sx, sy)
    goal = (gx, gy)

    print("\n--- Dynamic Navigation Started ---\n")

    steps = 0

    while current != goal:
        path, _ = astar(grid, current, goal, size)

        if not path or len(path) < 2:
            print("No path possible due to obstacles!")
            return

        # move one step
        current = path[1]
        steps += 1

        # dynamic obstacle appears
        ox = random.randint(0, size-1)
        oy = random.randint(0, size-1)
        grid[ox][oy] = 1

        print(f"Step {steps}: Moved to {current}, New obstacle at {(ox, oy)}")

    print("\nGoal reached successfully!")

    with open("../results/output.txt","a") as f:
        f.write(f"\nDynamic UGV reached goal in {steps} steps\n")