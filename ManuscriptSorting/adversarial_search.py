# adversarial_search.py
# Adversarial search for game scenarios

from grid_state import PuzzleState
from heuristics import h2_manhattan_distance


#    Minimax and Alpha-Beta Pruning
#    Simulates a 2-player game where:
#    - MAX player tries to solve the puzzle
# - MIN player tries to increase disorder


class AdversarialSearch:
        
    def __init__(self, start_state, goal_state):
        self.start = start_state
        self.goal = goal_state
        self.nodes_evaluated = 0
        self.pruned_count = 0
    
    #  Utility function for terminal states
    #   Returns negative Manhattan distance (lower is better for MAX)
    def utility(self, state):
        
        return -h2_manhattan_distance(state, self.goal)
    
    def is_terminal(self, state, depth, max_depth=4):
        # Check if we should stop searching
        return depth >= max_depth or state.board == self.goal.board
    
    def get_successors(self, state):
        #Generate all possible moves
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
    # Basic Minimax algorithm
    # MAX player maximizes utility
    # MIN player minimizes utility
    def minimax(self, state, depth, max_depth, is_max_player):
        
        self.nodes_evaluated += 1
        
        if self.is_terminal(state, depth, max_depth):
            return self.utility(state), None
        
        successors = self.get_successors(state)
        
        if is_max_player:
            # MAX wants highest utility
            max_eval = float('-inf')
            best_action = None
            
            for successor in successors:
                eval_score, _ = self.minimax(successor, depth + 1, max_depth, False)
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_action = successor.action
            
            return max_eval, best_action
        else:
            # MIN wants lowest utility
            min_eval = float('inf')
            best_action = None
            
            for successor in successors:
                eval_score, _ = self.minimax(successor, depth + 1, max_depth, True)
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_action = successor.action
            
            return min_eval, best_action
    # Alpha-Beta Pruning
    # More efficient version of minimax
    # Prunes branches that won't affect final decision
    def alpha_beta(self, state, depth, max_depth, alpha, beta, is_max_player):
        
        self.nodes_evaluated += 1
        
        if self.is_terminal(state, depth, max_depth):
            return self.utility(state), None
        
        successors = self.get_successors(state)
        
        if is_max_player:
            max_eval = float('-inf')
            best_action = None
            
            for successor in successors:
                eval_score, _ = self.alpha_beta(successor, depth + 1, max_depth, 
                                               alpha, beta, False)
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_action = successor.action
                
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    self.pruned_count += 1
                    break  # beta cutoff - MIN won't allow this path
            
            return max_eval, best_action
        else:
            min_eval = float('inf')
            best_action = None
            
            for successor in successors:
                eval_score, _ = self.alpha_beta(successor, depth + 1, max_depth,
                                               alpha, beta, True)
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_action = successor.action
                
                beta = min(beta, eval_score)
                if beta <= alpha:
                    self.pruned_count += 1
                    break  # alpha cutoff - MAX won't allow this path
            
            return min_eval, best_action
