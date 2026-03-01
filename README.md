Project Overview

This project implements a Dynamic Pathfinding Agent in a grid-based environment.
The agent finds a path from a Start node to a Goal node using Informed Search Algorithms.

The environment is dynamic — new obstacles can appear while the agent is moving.
If the current path becomes blocked, the agent automatically re-plans a new path from its current position.

This project demonstrates real-world path planning concepts used in robotics and navigation systems.

Features

Dynamic Grid Size (user-defined rows and columns)

Random Obstacle Generation (based on user-defined density)

Interactive Obstacle Placement and Removal (mouse controls)

A* Search Algorithm

Greedy Best First Search Algorithm

Manhattan Distance Heuristic

Euclidean Distance Heuristic

Dynamic Obstacle Spawning During Movement

Automatic Path Re-Planning

Real-Time Performance Metrics Display

🛠 Installation

Make sure Python 3.10 or higher is installed.

Install the required dependency:
pip install pygame

▶ How to Run the Project
Open the terminal inside the project folder and run:
python assignment_dynamic.py

After running the program, enter the following inputs:
Number of Rows
Number of Columns
Obstacle Density (Recommended: 0.2)
Dynamic Spawn Probability (Recommended: 0.05)

🎮 Controls
Key	Action
A	Select A* Algorithm
G	Select Greedy Search
M	Use Manhattan Heuristic
E	Use Euclidean Heuristic
SPACE	Start Search
Left Click	Add Obstacle
Right Click	Remove Obstacle

📊 Performance Metrics
The system displays:

Nodes Visited

Path Cost

Execution Time (in milliseconds)


Dynamic Re-Planning

While the agent is moving, new obstacles may randomly appear.
If a new obstacle blocks the remaining path:

The agent detects the blockage.

The agent stops movement.

The search algorithm runs again from the current position.

The agent continues toward the goal.

This simulates real-world dynamic navigation systems.
