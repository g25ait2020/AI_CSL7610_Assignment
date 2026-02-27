# mem_bound_and_local_search.py
# Advanced search algorithms: IDA* and Simulated Annealing

import time
import random
import math
from grid_state import PuzzleState
from heuristics import h1_misplaced_tiles, h2_manhattan_distance

class AdvancedSearch:
    #  Memory-efficient and local search algorithms
    
    
    def __init__(self, start_state, goal_state):
        self.start = start_state
        self.goal = goal_state
        self.explored_count = 0
        self.time_taken = 0
        
    def is_goal(self, state):
        return state.board == self.goal.board
    
    def get_successors(self, state):
        """Generate successor states"""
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
    
    # IDA* - Iterative Deepening A*
    # Memory efficient version of A*
    # Uses depth-first search with increasing cost thresholds
    def ida_star(self, heuristic='h2'):
        
        start_time = time.time()
        
        # choose heuristic
        if heuristic == 'h2':
            h_func = lambda s: h2_manhattan_distance(s, self.goal)
        else:
            h_func = lambda s: h1_misplaced_tiles(s, self.goal)
        
        def search(state, g, bound, path):
            # Recursive search within f-cost bound
            self.explored_count += 1
            f = g + h_func(state)
            
            if f > bound:
                return None, f
            
            if self.is_goal(state):
                return state, f
            
            min_bound = float('inf')
            
            for successor in self.get_successors(state):
                successor_tuple = successor.get_board_tuple()
                if successor_tuple not in path:
                    path.add(successor_tuple)
                    result, new_bound = search(successor, g + 1, bound, path)
                    
                    if result is not None:
                        return result, new_bound
                    
                    min_bound = min(min_bound, new_bound)
                    path.remove(successor_tuple)
            
            return None, min_bound
        
        # start with initial bound = h(start)
        bound = h_func(self.start)
        path = {self.start.get_board_tuple()}
        
        while True:
            result, new_bound = search(self.start, 0, bound, path)
            
            if result is not None:
                self.time_taken = time.time() - start_time
                return self.reconstruct_path(result), result.cost
            
            if new_bound == float('inf'):
                self.time_taken = time.time() - start_time
                return None
            
            bound = new_bound
    
    # Simulated Annealing - probabilistic local search
    # Occasionally accepts worse moves to escape local optima
    # Temperature decreases over time (cooling schedule)
        
    def simulated_annealing(self, initial_temp=1000, cooling_rate=0.95, max_iterations=10000):
        
        start_time = time.time()
        
        current = self.start
        current_cost = h2_manhattan_distance(current, self.goal)
        temperature = initial_temp
        
        best_state = current
        best_cost = current_cost
        path_taken = []
        
        for iteration in range(max_iterations):
            self.explored_count += 1
            
            if self.is_goal(current):
                self.time_taken = time.time() - start_time
                return path_taken, len(path_taken)
            
            # temperature too low, stop
            if temperature <= 0.01:
                break
            
            # get random next state
            successors = self.get_successors(current)
            if not successors:
                break
            
            next_state = random.choice(successors)
            next_cost = h2_manhattan_distance(next_state, self.goal)
            
            # calculate energy difference
            delta_e = next_cost - current_cost
            
            # accept if better, or with probability based on temperature
            if delta_e < 0 or random.random() < math.exp(-delta_e / temperature):
                current = next_state
                current_cost = next_cost
                if next_state.action:
                    path_taken.append(next_state.action)
                
                # track best solution
                if current_cost < best_cost:
                    best_state = current
                    best_cost = current_cost
            
            # cool down
            temperature *= cooling_rate
        
        self.time_taken = time.time() - start_time
        
        if best_cost == 0:
            return path_taken, len(path_taken)
        return None
