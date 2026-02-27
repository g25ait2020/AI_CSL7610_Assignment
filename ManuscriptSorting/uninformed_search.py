# uninformed_search.py
# Implementation of uninformed search strategies (BFS and DFS)

import time
from collections import deque
from grid_state import PuzzleState

class UninformedSearch:
    
    # Class containing BFS and DFS algorithms.
    # These don't use any heuristics - just brute force searching.
        
    def __init__(self, start_state, goal_state):
        self.start = start_state
        self.goal = goal_state
        self.explored_count = 0
        self.time_taken = 0
        
    def is_goal(self, state):
        # Check if we reached the goal
        return state.board == self.goal.board
    
    def get_successors(self, state):
        
        # Generate all possible next states from current state.
        # We can move the blank tile UP, DOWN, LEFT, or RIGHT.
        
        successors = []
        row, col = state.blank_pos
        
        # possible moves: (row_change, col_change, action_name)
        moves = [
            (-1, 0, 'UP'),
            (1, 0, 'DOWN'),
            (0, -1, 'LEFT'),
            (0, 1, 'RIGHT')
        ]

        for dr, dc, action in moves:
            new_row = row + dr
            new_col = col + dc
            
            # check if move is valid (within bounds)
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                # create a copy of the board
                new_board = [row[:] for row in state.board]
                
                # swap blank with adjacent tile
                new_board[row][col], new_board[new_row][new_col] = \
                    new_board[new_row][new_col], new_board[row][col]

                new_state = PuzzleState(new_board, state, action, state.cost + 1)

                successors.append(new_state)

        return successors
    
    def reconstruct_path(self, state):
        # Trace back from goal to start to get the path
        path = []
        current = state
        while current.parent is not None:
            path.append(current.action)
            current = current.parent
        path.reverse()
        return path
    
    def bfs(self):
        
        # Breadth-First Search
        # Explores level by level, guarantees shortest path
        
        start_time = time.time()
        
        # use a queue for BFS
        frontier = deque([self.start])
        explored = set()
        explored.add(self.start.get_board_tuple())
        
        while frontier:
            state = frontier.popleft()
            self.explored_count += 1
            
            if self.is_goal(state):
                self.time_taken = time.time() - start_time
                return self.reconstruct_path(state), state.cost
            
            # expand current state
            for successor in self.get_successors(state):
                successor_tuple = successor.get_board_tuple()
                if successor_tuple not in explored:
                    explored.add(successor_tuple)
                    frontier.append(successor)
        
        self.time_taken = time.time() - start_time
        return None
    
    def dfs(self, max_depth=50):
        
        # Depth-First Search
        # Goes deep first, might not find shortest path
        # Added depth limit to prevent infinite loops
        
        start_time = time.time()
        
        def dfs_recursive(state, explored, depth):
            self.explored_count += 1
            
            if self.is_goal(state):
                return state
            
            if depth >= max_depth:
                return None

            explored.add(state.get_board_tuple())
            
            for successor in self.get_successors(state):
                successor_tuple = successor.get_board_tuple()
                if successor_tuple not in explored:
                    result = dfs_recursive(successor, explored, depth + 1)
                    if result is not None:
                        return result
            
            # backtrack - remove from explored when we go back up
            explored.remove(state.get_board_tuple())
            return None
        
        explored = set()
        result = dfs_recursive(self.start, explored, 0)
        self.time_taken = time.time() - start_time
        
        if result:
            return self.reconstruct_path(result), result.cost
        return None
