Dynamic Pathfinding Agent

A grid-based Dynamic Path Planning System using A* and Greedy Best First Search with real-time obstacle re-planning.

Project Description

The Dynamic Pathfinding Agent is a grid-based navigation system that computes a path from a Start node to a Goal node using informed search algorithms.

Unlike static pathfinding systems, this implementation supports:

Dynamic obstacle generation

Real-time obstacle spawning

Automatic path re-planning

This project simulates real-world navigation scenarios such as robotics, autonomous vehicles, and intelligent agents.

Objectives

Implement A* Search

Implement Greedy Best First Search

Support Manhattan and Euclidean Heuristics

Handle Dynamic Obstacles

Algorithms Implemented
A* Search

Uses the evaluation function:

f(n) = g(n) + h(n)

g(n) → Cost from start node to current node

h(n) → Heuristic estimate to goal

A* guarantees the optimal path if the heuristic is admissible.

Greedy Best First Search

Uses:

f(n) = h(n)

Selects the node that appears closest to the goal

Faster in simple environments

Not guaranteed to find the shortest path

Heuristics Used
Manhattan Distance

Used for grid movement without diagonal movement.

Formula:
|x1 - x2| + |y1 - y2|

Euclidean Distance

Represents straight-line distance between two points.

Formula:
√((x1 - x2)² + (y1 - y2)²)

System Features

Dynamic Grid Size (User Input)

Random Obstacle Generation

Interactive Obstacle Editing

Dynamic Obstacle Spawning

Automatic Re-Planning

Performance Metrics Display

Color-Coded Visualization:

Frontier Nodes (Yellow)

Visited Nodes (Blue)

Final Path (Green)

Installation

Ensure Python 3.10 or higher is installed.

Install dependency:

pip install pygame
How to Run

Inside the project folder, execute:

python assignment_dynamic.py

Then enter:

Rows

Columns

Obstacle Density (Recommended: 0.2)

Dynamic Spawn Probability (Recommended: 0.05)
Perform Automatic Re-Planning

Display Real-Time Performance Metrics


Performance Metrics

The system displays:

Nodes Visited

Path Cost

Execution Time (milliseconds)

Dynamic Re-Planning Mechanism

During traversal:

New obstacles may spawn randomly.

If the current path becomes blocked,

The agent detects the blockage.

The search algorithm runs again from the current position.

The agent continues toward the goal.

This ensures adaptive and intelligent navigation.

Test Cases
Best Case Scenario

Low obstacle density

Minimal node expansion

Fast execution

Worst Case Scenario

High obstacle density

Large search space exploration

Increased execution time
