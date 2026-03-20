import heapq
import random
import time

# ===================== PART 1: DIJKSTRA =====================

def dijkstra():
    graph = {
        "Hyderabad": [("Bangalore", 570), ("Mumbai", 710), ("Chennai", 630)],
        "Bangalore": [("Hyderabad", 570), ("Chennai", 350), ("Mumbai", 980)],
        "Mumbai": [("Hyderabad", 710), ("Delhi", 1400), ("Ahmedabad", 530)],
        "Delhi": [("Mumbai", 1400), ("Kolkata", 1500), ("Jaipur", 280)],
        "Chennai": [("Hyderabad", 630), ("Bangalore", 350), ("Kolkata", 1670)],
        "Kolkata": [("Delhi", 1500), ("Chennai", 1670)],
        "Ahmedabad": [("Mumbai", 530), ("Jaipur", 660)],
        "Jaipur": [("Delhi", 280), ("Ahmedabad", 660)],
    }

    start = input("Enter starting city: ")

    pq = [(0, start)]
    distances = {city: float('inf') for city in graph}
    distances[start] = 0

    while pq:
        current_distance, current_city = heapq.heappop(pq)

        for neighbor, weight in graph[current_city]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    print("\nShortest distances:\n")
    for city, dist in distances.items():
        print(city, "→", dist, "km")


# ===================== PART 2: STATIC UGV =====================

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def create_grid(size, density):
    grid = [[0 for _ in range(size)] for _ in range(size)]
    obstacles = int(size * size * density)

    for _ in range(obstacles):
        x = random.randint(0, size-1)
        y = random.randint(0, size-1)
        grid[x][y] = 1

    return grid

def astar(grid, start, goal, size):
    pq = [(0, start)]
    came_from = {}
    cost = {start: 0}
    nodes = 0

    while pq:
        _, current = heapq.heappop(pq)
        nodes += 1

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

    # Reconstruct path
    path = []
    node = goal
    while node in came_from:
        path.append(node)
        node = came_from[node]
    path.append(start)
    path.reverse()

    return path, nodes

def static_ugv():
    size = 20
    start = (0,0)
    goal = (19,19)

    print("\nChoose obstacle density:")
    print("1. Low (0.1)")
    print("2. Medium (0.2)")
    print("3. High (0.3)")

    choice = input("Enter choice: ")

    if choice == "1":
        density = 0.1
    elif choice == "2":
        density = 0.2
    else:
        density = 0.3

    grid = create_grid(size, density)

    start_time = time.time()
    path, nodes = astar(grid, start, goal, size)
    end_time = time.time()

    print("\n--- RESULTS ---")
    print("Density:", density)
    print("Path Length:", len(path))
    print("Nodes Explored:", nodes)
    print("Time Taken:", end_time - start_time)


# ===================== PART 3: DYNAMIC UGV =====================

def dynamic_ugv():
    size = 20
    grid = [[0 for _ in range(size)] for _ in range(size)]

    start = (0,0)
    goal = (19,19)
    current = start

    print("\nSimulating dynamic obstacles...\n")

    while current != goal:
        path, _ = astar(grid, current, goal, size)

        if not path:
            print("No path possible!")
            return

        # Move step-by-step
        if len(path) > 1:
            current = path[1]

        # Add new obstacle
        x = random.randint(0, size-1)
        y = random.randint(0, size-1)
        grid[x][y] = 1

        print("Moved to:", current, "| New obstacle at:", (x,y))

    print("\nGoal reached successfully!")


# ===================== MAIN MENU =====================

def main():
    while True:
        print("\n===== UGV PATH PLANNING MENU =====")
        print("1. Dijkstra (India Cities)")
        print("2. UGV Static Obstacles")
        print("3. UGV Dynamic Obstacles")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            dijkstra()
        elif choice == "2":
            static_ugv()
        elif choice == "3":
            dynamic_ugv()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

main()