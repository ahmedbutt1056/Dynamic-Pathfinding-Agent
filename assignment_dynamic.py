import pygame
import random
import math
import time
from queue import PriorityQueue


rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))

cell = 25
width = rows * cell
height = cols * cell

pygame.init()
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Dynamic Pathfinding Assignment")



white = (255,255,255)
black = (0,0,0)
green = (0,255,0)
red = (255,0,0)
yellow = (255,255,0)
blue = (0,0,255)


# GRID

grid = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(0)
    grid.append(row)

start = (0,0)
goal = (rows-1, cols-1)

# HEURISTICS

def manhattan(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def euclidean(a,b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

algo_type = "astar"
heuristic_type = "manhattan"

# DRAW FUNCTION

def draw():
    win.fill(white)

    for i in range(rows):
        for j in range(cols):

            color = white

            if grid[i][j] == 1:
                color = black
            if grid[i][j] == 2:
                color = blue
            if grid[i][j] == 3:
                color = yellow
            if grid[i][j] == 4:
                color = green

            pygame.draw.rect(win, color, (i*cell, j*cell, cell, cell))
            pygame.draw.rect(win, black, (i*cell, j*cell, cell, cell),1)

    pygame.draw.rect(win, red, (start[0]*cell,start[1]*cell,cell,cell))
    pygame.draw.rect(win, green, (goal[0]*cell,goal[1]*cell,cell,cell))

    pygame.display.update()

# NEIGHBORS

def neighbors(node):
    x,y = node
    n = []

    if x>0:
        n.append((x-1,y))
    if x<rows-1:
        n.append((x+1,y))
    if y>0:
        n.append((x,y-1))
    if y<cols-1:
        n.append((x,y+1))

    return n

# SEARCH FUNCTION

def search(current_start):

    start_time = time.time()

    open_set = PriorityQueue()
    open_set.put((0,current_start))

    came = {}
    g_score = {current_start:0}
    visited_nodes = 0

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != 1:
                grid[i][j] = 0

    while not open_set.empty():

        current = open_set.get()[1]
        visited_nodes += 1

        if current != current_start:
            grid[current[0]][current[1]] = 2  

        if current == goal:
            break

        for n in neighbors(current):

            if grid[n[0]][n[1]] == 1:
                continue

            temp_g = g_score[current] + 1

            if n not in g_score or temp_g < g_score[n]:

                g_score[n] = temp_g

                if heuristic_type == "manhattan":
                    h = manhattan(n,goal)
                else:
                    h = euclidean(n,goal)

                if algo_type == "astar":
                    f = temp_g + h
                else:
                    f = h

                open_set.put((f,n))
                came[n] = current
                grid[n[0]][n[1]] = 3  

        draw()

    path = []
    temp = goal

    while temp in came:
        path.append(temp)
        temp = came[temp]

    path.reverse()

    for p in path:
        grid[p[0]][p[1]] = 4

    end_time = time.time()

    print("Nodes Visited:", visited_nodes)
    print("Path Cost:", len(path))
    print("Execution Time (ms):", (end_time-start_time)*1000)

    draw()

    return path


# RANDOM MAP

def random_map(density):
    for i in range(rows):
        for j in range(cols):
            if random.random()<density and (i,j)!=start and (i,j)!=goal:
                grid[i][j] = 1

# DYNAMIC SPAWN

def spawn_obstacle(prob):
    if random.random()<prob:
        x = random.randint(0,rows-1)
        y = random.randint(0,cols-1)
        if (x,y)!=start and (x,y)!=goal:
            grid[x][y] = 1


density = float(input("Obstacle density (0.2 recommended): "))
spawn_prob = float(input("Dynamic spawn probability (0.05 recommended): "))

random_map(density)

path = []
agent = start
index = 0

run = True
clock = pygame.time.Clock()

while run:

    clock.tick(5)
    draw()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

        if pygame.mouse.get_pressed()[0]:
            pos = pygame.mouse.get_pos()
            x = pos[0]//cell
            y = pos[1]//cell
            if (x,y)!=start and (x,y)!=goal:
                grid[x][y] = 1

        if pygame.mouse.get_pressed()[2]:
            pos = pygame.mouse.get_pos()
            x = pos[0]//cell
            y = pos[1]//cell
            grid[x][y] = 0

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                path = search(agent)
                index = 0

            if event.key == pygame.K_m:
                heuristic_type = "manhattan"
                print("Manhattan Selected")

            if event.key == pygame.K_e:
                heuristic_type = "euclidean"
                print("Euclidean Selected")

            if event.key == pygame.K_a:
                algo_type = "astar"
                print("A* Selected")

            if event.key == pygame.K_g:
                algo_type = "gbfs"
                print("Greedy Selected")

    if path and agent != goal:

        spawn_obstacle(spawn_prob)

        if index < len(path):
            next_node = path[index]

            if grid[next_node[0]][next_node[1]] == 1:
                print("Replanning...")
                path = search(agent)
                index = 0
            else:
                agent = next_node
                start = agent
                index += 1

pygame.quit()