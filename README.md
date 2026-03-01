Dynamic Pathfinding Agent

A grid-based Dynamic Path Planning System using A* and Greedy Best First Search with real-time obstacle re-planning.

📖 Project Description

The Dynamic Pathfinding Agent is a grid-based navigation system that computes a path from a Start node to a Goal node using Informed Search Algorithms.

Unlike static pathfinding systems, this implementation supports:

Dynamic obstacle generation

Real-time obstacle spawning

Automatic path re-planning

This simulates real-world navigation scenarios such as robotics, autonomous vehicles, and intelligent agents.

🎯 Objectives

✔ Implement A* Search
✔ Implement Greedy Best First Search
✔ Support Manhattan & Euclidean Heuristics
✔ Handle Dynamic Obstacles
✔ Perform Automatic Re-Planning
✔ Display Real-Time Metrics

🧠 Algorithms Implemented
🔹 A* Search

Uses the evaluation function:

f(n) = g(n) + h(n)

g(n) → Cost from start node to current node

h(n) → Heuristic estimate to goal

✅ Guarantees optimal path (with admissible heuristic)

🔹 Greedy Best First Search

Uses:

f(n) = h(n)

Selects the node that appears closest to the goal

Faster in simple environments

Not always optimal

📐 Heuristics Used
📍 Manhattan Distance

Used for grid movement without diagonals.

∣
𝑥
1
−
𝑥
2
∣
+
∣
𝑦
1
−
𝑦
2
∣
∣x
1
	​

−x
2
	​

∣+∣y
1
	​

−y
2
	​

∣
📍 Euclidean Distance

Straight-line distance between two points.

√
(
(
𝑥
1
−
𝑥
2
)
2
+
(
𝑦
1
−
𝑦
2
)
2
)
√((x
1
	​

−x
2
	​

)
2
+(y
1
	​

−y
2
	​

)
2
)
⚙ System Features

🔲 Dynamic Grid Size (User Input)

🎲 Random Obstacle Generation

🖱 Interactive Obstacle Editing

🔄 Dynamic Obstacle Spawning

♻ Automatic Re-Planning

📊 Performance Metrics Display

🎨 Color-Coded Visualization

🟡 Frontier Nodes

🔵 Visited Nodes

🟢 Final Path

🛠 Installation

Ensure Python 3.10+ is installed.

Install dependency:

pip install pygame
▶ How to Run

Inside project folder, execute:

python assignment_dynamic.py

Then enter:

Rows

Columns

Obstacle Density (Recommended: 0.2)

Spawn Probability (Recommended: 0.05)

🎮 Controls
Key	Function
A	Select A* Algorithm
G	Select Greedy Search
M	Manhattan Heuristic
E	Euclidean Heuristic
SPACE	Start Search
Left Click	Add Obstacle
Right Click	Remove Obstacle
📊 Performance Metrics

The system displays:

Nodes Visited

Path Cost

Execution Time (milliseconds)

🔁 Dynamic Re-Planning Mechanism

During traversal:

New obstacles may spawn randomly.

If the current path becomes blocked,

The agent detects the collision.

The search algorithm is re-executed from the current position.

The agent continues toward the goal.

This ensures adaptive and intelligent navigation.

🧪 Test Cases
✅ Best Case Scenario

Low obstacle density

Minimal node expansion

Fast execution

❌ Worst Case Scenario

High obstacle density

Large search space exploration

Increased execution time

Screenshots are available in the /screenshots directory.
