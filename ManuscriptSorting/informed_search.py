# informed_search.py
# Informed search algorithms that use heuristics

import heapq
import time
from grid_state import PuzzleState
from heuristics import h1_misplaced_tiles, h2_manhattan_distance

# Implements Greedy Best-First and A* search.
# These use heuristics to guide the search more intelligently.
class InformedSearch:
    
    def __init__(self, start_state, goal_state):
        self.start = start_state
        self.goal = goal_state
        self.explored_count = 0
        self.time_taken = 0
        
    def is_goal(self, state):
        return state.board == self.goal.board
    
    def get_successors(self, state):
        #Generate successor states
        successors = []
        row, col = state.blank_pos
        moves = [(-1, 0, 'UP'), (1, 0, 'DOWN'), (0, -1, 'LEFT'), (0, 1, 'RIGHT')]
        
        for dr, dc, action in moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_board = [row[:] for row in state.board]
                new_board[row][col], new_board[new_row][new_col] = \
                    new_board[new_row][new_col], new_board[row][col]
                
                new_state = PuzzleState(new_board, state, action, state.cost + 1)
                successors.append(new_state)
        
        return successors
    
    def reconstruct_path(self, state):
        path = []
        current = state
        while current.parent is not None:
            path.append(current.action)
            current = current.parent
        path.reverse()
        return path
    
    # Greedy Best-First Search
    # Always expands the node that looks closest to goal (based on h(n))
    # Fast but not guaranteed to find optimal solution
    def greedy_best_first(self, heuristic='h2'):
        
        start_time = time.time()
        
        # choose which heuristic to use
        if heuristic == 'h2':
            h_func = lambda s: h2_manhattan_distance(s, self.goal)
        elif heuristic == 0:
            h_func = lambda s: 0
        else:
            h_func = lambda s: h1_misplaced_tiles(s, self.goal)
        
        frontier = []
        heapq.heappush(frontier, (h_func(self.start), 0, self.start))
        explored = set()
        counter = 1  # for breaking ties in heap
        
        while frontier:
            _, _, state = heapq.heappop(frontier)
            
            if state.get_board_tuple() in explored:
                continue
            
            self.explored_count += 1
            explored.add(state.get_board_tuple())
            
            if self.is_goal(state):
                self.time_taken = time.time() - start_time
                return self.reconstruct_path(state), state.cost
            
            for successor in self.get_successors(state):
                if successor.get_board_tuple() not in explored:
                    h = h_func(successor)
                    heapq.heappush(frontier, (h, counter, successor))
                    counter += 1
        
        self.time_taken = time.time() - start_time
        return None
    # A* Search
    # Uses f(n) = g(n) + h(n)
    # g(n) = cost so far, h(n) = estimated cost to goal
    # Guaranteed to find optimal solution if h is admissible
    def a_star(self, heuristic='h2'):
        
        start_time = time.time()
        
        # choose heuristic
        if heuristic == 'h2':
            h_func = lambda s: h2_manhattan_distance(s, self.goal)
        else:
            h_func = lambda s: h1_misplaced_tiles(s, self.goal)
        
        frontier = []
        g_score = {self.start.get_board_tuple(): 0}
        f_score = {self.start.get_board_tuple(): h_func(self.start)}
        
        heapq.heappush(frontier, (f_score[self.start.get_board_tuple()], 0, self.start))
        explored = set()
        counter = 1
        
        while frontier:
            _, _, state = heapq.heappop(frontier)
            state_tuple = state.get_board_tuple()
            
            if state_tuple in explored:
                continue
            
            self.explored_count += 1
            explored.add(state_tuple)
            
            if self.is_goal(state):
                self.time_taken = time.time() - start_time
                return self.reconstruct_path(state), state.cost
            
            for successor in self.get_successors(state):
                successor_tuple = successor.get_board_tuple()
                
                if successor_tuple in explored:
                    continue
                
                tentative_g = state.cost + 1
                
                # only update if we found a better path
                if successor_tuple not in g_score or tentative_g < g_score[successor_tuple]:
                    g_score[successor_tuple] = tentative_g
                    h = h_func(successor)
                    f = tentative_g + h
                    f_score[successor_tuple] = f
                    heapq.heappush(frontier, (f, counter, successor))
                    counter += 1
        
        self.time_taken = time.time() - start_time
        return None
