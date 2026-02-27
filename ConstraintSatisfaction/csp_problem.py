# csp_problem.py
# Core CSP (Constraint Satisfaction Problem) implementation

from collections import defaultdict
from typing import Dict, List, Set, Optional

"""
Represents a Constraint Satisfaction Problem
    
For our security bot scheduling:
    - Variables: Slot1, Slot2, Slot3, Slot4
    - Domain: {A, B, C} for each slot (except Slot4 which can't have C)
    - Constraints: No back-to-back, Bot C maintenance, minimum coverage
"""
class CSProblem:
    
    
    def __init__(self, variables, domains, constraints):
        self.variables = variables  # list of slot names
        self.domains = {var: domain.copy() for var, domain in domains.items()}
        self.original_domains = {var: domain.copy() for var, domain in domains.items()}
        self.constraints = constraints
        
        # keep track of performance
        self.assignments_tried = 0
        self.backtracks = 0
        self.inferences_made = 0
    
    """
    Check if assigning 'value' to 'var' is consistent with current assignment
        
    We need to check:
        1. Bot C can't work Slot 4 (maintenance)
        2. No bot can work consecutive slots
        3. All bots must eventually be used (checked when complete)
    """   
    def is_consistent(self, assignment, var, value):
        
        # create temporary assignment to test
        temp = assignment.copy()
        temp[var] = value
        
        # Constraint 1: Bot C maintenance - can't work Slot 4
        if var == 'Slot4' and value == 'C':
            return False
        
        # Constraint 2: No back-to-back assignments
        slot_num = int(var.replace('Slot', ''))
        
        # check if previous slot has same bot
        if slot_num > 1:
            prev_slot = f'Slot{slot_num - 1}'
            if prev_slot in temp and temp[prev_slot] == value:
                return False
        
        # check if next slot has same bot
        if slot_num < 4:
            next_slot = f'Slot{slot_num + 1}'
            if next_slot in temp and temp[next_slot] == value:
                return False
        
        return True
    
    def is_complete(self, assignment):
        # Check if we have a valid complete assignment
        # first, make sure all slots are assigned
        if len(assignment) != len(self.variables):
            return False
        
        # Constraint 3: minimum coverage - all bots must be used
        bots_used = set(assignment.values())
        all_bots = {'A', 'B', 'C'}
        
        return bots_used == all_bots
    
    def get_neighbors(self, var):
        # Get adjacent slots (neighbors in constraint graph)
        slot_num = int(var.replace('Slot', ''))
        neighbors = []
        
        if slot_num > 1:
            neighbors.append(f'Slot{slot_num - 1}')
        if slot_num < 4:
            neighbors.append(f'Slot{slot_num + 1}')
        
        return neighbors
