# heuristics.py
# Heuristics for variable and value ordering in CSP

"""
MRV - Minimum Remaining Values heuristic
Choose the variable with the fewest legal values left
    
This is also called "most constrained variable" or "fail-first" heuristic.
The idea is to detect failures early by choosing variables most likely to fail.
"""
def select_mrv_variable(csp, assignment):
    
    # get unassigned variables
    unassigned = [v for v in csp.variables if v not in assignment]
    
    if not unassigned:
        return None
    
    # for each unassigned variable, count how many legal values it has
    def count_legal_values(var):
        count = 0
        for value in csp.domains[var]:
            if csp.is_consistent(assignment, var, value):
                count += 1
        return count
    
    # return the variable with minimum count
    # this is the most constrained variable
    return min(unassigned, key=count_legal_values)

"""
Order domain values for a variable
    
Could implement Least Constraining Value (LCV) heuristic here,
    but for simplicity we'll just use alphabetical order.
    
LCV would choose the value that rules out the fewest choices
    for neighboring variables.
"""
def order_domain_values(csp, var, assignment):
    
    # just return sorted list for now
    return sorted(list(csp.domains[var]))

"""
Degree heuristic - choose variable involved in most constraints
    Useful as a tie-breaker with MRV
"""
def degree_heuristic(csp, assignment):
    
    unassigned = [v for v in csp.variables if v not in assignment]
    
    if not unassigned:
        return None
    
    # count how many unassigned neighbors each variable has
    def count_unassigned_neighbors(var):
        neighbors = csp.get_neighbors(var)
        return sum(1 for n in neighbors if n not in assignment)
    
    return max(unassigned, key=count_unassigned_neighbors)
