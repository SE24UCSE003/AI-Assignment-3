import heapq
import random
import time

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(grid, start, goal, size):
    pq = [(0, start)]
    came_from = {}
    cost = {start: 0}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            break

        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            next_node = (current[0]+dx, current[1]+dy)

            if 0 <= next_node[0] < size and 0 <= next_node[1] < size:
                if grid[next_node[0]][next_node[1]] == 1:
                    continue

                new_cost = cost[current] + 1

                if next_node not in cost or new_cost < cost[next_node]:
                    cost[next_node] = new_cost
                    priority = new_cost + heuristic(goal, next_node)
                    heapq.heappush(pq, (priority, next_node))
                    came_from[next_node] = current

    # reconstruct path
    path = []
    node = goal
    while node in came_from:
        path.append(node)
        node = came_from[node]
    path.append(start)
    path.reverse()

    return path, cost.get(goal, float('inf'))

def run_static():
    size = 20

    print("\nEnter Start Coordinates (0–19):")
    sx = int(input("Start X: "))
    sy = int(input("Start Y: "))

    print("\nEnter Goal Coordinates (0–19):")
    gx = int(input("Goal X: "))
    gy = int(input("Goal Y: "))

    print("\nEnter obstacle density (low / medium / high):")
    choice = input().lower()

    if choice == "low":
        density = 0.1
    elif choice == "medium":
        density = 0.2
    elif choice == "high":
        density = 0.3
    else:
        print("Invalid input, defaulting to medium")
        density = 0.2

    grid = [[0]*size for _ in range(size)]

    # place obstacles
    for _ in range(int(size*size*density)):
        grid[random.randint(0,size-1)][random.randint(0,size-1)] = 1

    start = (sx, sy)
    goal = (gx, gy)

    start_time = time.time()
    path, cost = astar(grid, start, goal, size)
    end_time = time.time()

    print("\n===== RESULTS =====")
    print("Path length:", len(path))
    print("Cost:", cost)
    print("Time taken:", end_time - start_time)

    with open("../results/output.txt","a") as f:
        f.write(f"\nStatic UGV: Length={len(path)} Cost={cost} Time={end_time-start_time}\n")