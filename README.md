*_This project has been created as part of the 42 curriculum by obakri_*

# Fly-in:

## Description :
Fly-in is a Python project that aims to design a system that efficiently routes a fleet of drones from a central
base (start) to a target location (end), while navigating this dynamic network under
a set of strict constraints and optimization goals.

the main objective is to move all drones from the start zone to the end zone in the fewest possible simulation turns.

## Instructions:

### Requirements:
- Python 3.10 or later
- uv package manager

### Installation:
Fist clone this project : 
```bash
    git clone <this_repo_URL>
```
To install dependecies :

``` bash
    make install
```
To run this project :

``` bash
    make run
```
or directly :

```bash
    uv run python3 src <map_file>
```
To Clean:

```bash
    make clean
```

## Algorithm Choices and Implementation Strategy:

### Pathfinding: Yen's K-Shortest Paths Algorithm
Rather than relying on a single shortest path (Dijkstra), i implemented **Yen's algorithm** to generate multiple candidate paths ranked by cost. This approach provides flexibility when distributing drones across the network.

**Why Yen's Algorithm?**
- Generates K diverse paths without recomputing the entire graph each time
- Avoids bottleneck congestion by providing alternatives
- Scales reasonably well for the map sizes we handle

**Implementation Details:**
- We run Dijkstra's algorithm iteratively, penalizing edges in previously found paths to encourage diversity
- Paths are stored in a dictionary keyed by cost, allowing us to quickly access cheaper alternatives

### Path Assignment: Greedy Bottleneck-Aware Strategy
Once paths are available, we assign drones using a **greedy algorithm with bottleneck analysis**. This is the core optimization strategy.

**Bottleneck Analysis:**
Each path has a bottleneck—the narrowest constraint (zone or connection) that limits throughput. We calculate:
`bottleneck = min(all zone capacities, all connection capacities on the path)` This single number tells us: **"How many drones can move through this path simultaneously?"**

**Greedy Assignment:**

For each drone, we calculate an estimated finish time for every available path: `estimated_time = path_cost + (drones_already_on_path × (1 / bottleneck))`.
We assign the drone to the path with the **minimum estimated time**. This naturally balances the network:
- Paths with high bottleneck capacity absorb more drones
- Paths with low bottleneck capacity receive fewer drones
- No path gets overloaded unnecessarily

**Why This Works:**
- The penalty term `(1 / bottleneck)` scales inversely with capacity
- Narrow bottlenecks (1 or 2) create large penalties, deterring drone assignment
- Wide paths (5+) have small penalties, naturally attracting drones
- Greedy selection ensures drones spread efficiently without complex optimization

### Simulation Engine: Turn-Based Discrete Movement
The simulation runs in discrete turns with strict capacity enforcement.

**Movement Logic:**

1. For each drone, check if the next zone is available
2. If available, reserve the zone and move the drone
3. If unavailable, the drone waits (implicit queueing)
4. Drones moving out free capacity in the same turn
5. Advance to next turn when all active drones have moved

**Special Handling: Restricted Zones**

Restricted zones require 2 turns to traverse. When a drone moves to a restricted zone:
- Reserve both turn N (entry) and turn N+1 (exit)
- Drone must complete the move; cannot wait on the connection
- This prevents drones from blocking connections indefinitely

## Visual Representation Features

The visualization uses **pygame** to display real-time drone movement and network topology. Zones are rendered as colored circles with labels, and connections are drawn as white lines. Drones animate smoothly between zones using vector-based interpolation, moving diagonally when needed. The visualization displays:

- **Turn counter**: Real-time simulation metrics in the top-left

- **Smooth drone animation**: Drones move at constant velocity toward their target zones

This real-time feedback helps validate that the scheduler respects capacity constraints and that drones follow intelligent paths through the network.

## Resources:
- [Dijkstra's Algorithm – Explained with a Pseudocode Example](https://wwwfreecodecamp.org/news/dijkstras-algorithm-explained-with-a-pseudocode-example/)
- [Algorithme de Dijkstra](https://fr.wikipedia.org/wiki/Algorithme_de_Dijkstra)
- [Finding the K Shortest Paths Using Yen's Algorithm in Python](https://dev.to/whoakarsh/finding-the-k-shortest-paths-using-yens-algorithm-in-python-1gka)
- [Graph Theory - Weighted Graphs](https://www.tutorialspoint.com/graph_theory/graph_theory_weighted_graphs.htm)
- [uv documentation](https://docs.astral.sh/uv/)

### AI usage:
- Understand yen's and djikstra's algorithm
- Understand some mypy errors
- Structuring this README


#### Made by ❤️