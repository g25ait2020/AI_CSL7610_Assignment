# grid_state.py
# Contains the state representation for the 8-puzzle problem

class PuzzleState:
    
    # This class represents a single state in our puzzle.
    # Each state has a board configuration, parent state, and the move that got us here.
    
    
    def __init__(self, board, parent=None, action=None, cost=0):
        self.board = board
        self.parent = parent
        self.action = action  # which move brought us to this state
        self.cost = cost  # g(n) - cost from start
        self.blank_pos = self.find_blank()
        
    def find_blank(self):
        # Find where the blank tile 'B' is located
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 'B':
                    return (i, j)
        return (0, 0)
    
    def __eq__(self, other):
        # Check if two states are equal by comparing boards
        if not isinstance(other, PuzzleState):
            return False
        return self.board == other.board
    
    def __hash__(self):
        # Make state hashable so we can use it in sets
        return hash(str(self.board))
    
    def __lt__(self, other):
        # needed for heapq when priorities are equal
        return False
    
    def get_board_string(self):
        # Return a nice string representation of the board
        result = []
        for row in self.board:
            result.append(' '.join(str(x) for x in row))
        return '\n'.join(result)
    
    def get_board_tuple(self):
        # Convert board to tuple for hashing
        return tuple(tuple(row) for row in self.board)
