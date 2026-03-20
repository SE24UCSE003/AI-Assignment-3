AI Assignment 3 - UGV Path Planning
Overview
This project implements pathfinding algorithms for an Unmanned Ground Vehicle (UGV) using:

- Dijkstra’s Algorithm (for city road networks)
- A* Algorithm (for grid-based navigation)
- Dynamic replanning for moving obstacles

 1. Dijkstra Algorithm
- Finds shortest path between Indian cities
- Uses real-world inspired road distances
- User inputs start and destination city

2. Static UGV Path Planning
- Grid-based environment (20x20 simulation of 70x70 km)
- Three obstacle densities:
  - Low (10%)
  - Medium (20%)
  - High (30%)
- Uses A* Algorithm
- Outputs:
  - Path length
  - Cost
  - Time taken

3. Dynamic UGV Navigation
- Obstacles appear during movement
- Path is recalculated in real-time
- Inspired by D* Lite algorithm

Project Structure
UGV_Assignment/
│
├── src/
│ ├── main.py
│ ├── dijkstra.py
│ ├── static_ugv.py
│ └── dynamic_ugv.py
│
├── data/
│ └── india_cities.json
│
├── results/
│ └── output.txt
│
├── AI_Assignment_3_Report.pdf
├── README.md

How to Run

```bash
cd src
python3 main.py
