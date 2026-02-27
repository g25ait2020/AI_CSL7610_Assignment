# heuristics.py
# Heuristic functions to guide our search

# Heuristic 1: Misplaced tiles

def h1_misplaced_tiles(state, goal):    
    misplaced = 0
    for i in range(3):
        for j in range(3):
            if state.board[i][j] != 'B' and state.board[i][j] != goal.board[i][j]:
                misplaced += 1
    return misplaced

# Heuristic 2: Sum of Manhattan distances
# More accurate - measures how far each tile is from its goal position
# Manhattan distance = |x1-x2| + |y1-y2|

def h2_manhattan_distance(state, goal):
    distance = 0
    
    # first, figure out where each tile should be in the goal
    goal_positions = {}
    for i in range(3):
        for j in range(3):
            if goal.board[i][j] != 'B':
                goal_positions[goal.board[i][j]] = (i, j)
    
    # now calculate distance for each tile in current state
    for i in range(3):
        for j in range(3):
            tile = state.board[i][j]
            if tile != 'B' and tile in goal_positions:
                goal_i, goal_j = goal_positions[tile]
                distance += abs(i - goal_i) + abs(j - goal_j)
    
    return distance
