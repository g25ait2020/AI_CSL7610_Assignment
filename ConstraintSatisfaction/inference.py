# inference.py
# Inference methods for CSP: Forward Checking and Arc Consistency (AC-3)

from collections import defaultdict

"""
Forward Checking - look ahead to reduce domains of unassigned neighbors
    
When we assign a value to a variable, we remove inconsistent values
    from the domains of unassigned neighboring variables.
    
Returns a dict of removed values if successful, None if we detect failure.
"""
def forward_checking(csp, assignment, var, value):
    
    csp.inferences_made += 1
    removed = defaultdict(set)
    
    # get neighbors (adjacent slots)
    neighbors = csp.get_neighbors(var)
    
    for neighbor in neighbors:
        # only process unassigned neighbors
        if neighbor not in assignment:
            # the assigned value can't be used in adjacent slot (no back-to-back)
            if value in csp.domains[neighbor]:
                removed[neighbor].add(value)
                csp.domains[neighbor].remove(value)
            
            # if domain becomes empty, we've hit a dead end
            if len(csp.domains[neighbor]) == 0:
                # restore what we removed and return failure
                restore_domains(csp, removed)
                return None
    
    return dict(removed)


def restore_domains(csp, removed):
    # Put back the values we removed during forward checking
    for var, values in removed.items():
        csp.domains[var].update(values)

"""
AC-3 Algorithm - Arc Consistency checking
    
Makes the CSP arc-consistent by ensuring that for every value in a variable's
    domain, there exists a compatible value in each neighboring variable's domain.
    
Returns True if CSP is arc-consistent, False if we find an inconsistency.
"""
def ac3(csp):
    
    # create a queue of all arcs (directed edges)
    queue = []
    
    for var in csp.variables:
        neighbors = csp.get_neighbors(var)
        for neighbor in neighbors:
            queue.append((var, neighbor))
    
    # process arcs until queue is empty
    while queue:
        xi, xj = queue.pop(0)
        
        # try to revise domain of xi based on xj
        if revise(csp, xi, xj):
            # if domain of xi becomes empty, no solution exists
            if len(csp.domains[xi]) == 0:
                return False
            
            # add arcs from neighbors of xi back to queue
            # (except the arc from xj, since we just processed it)
            neighbors = csp.get_neighbors(xi)
            for xk in neighbors:
                if xk != xj:
                    queue.append((xk, xi))
    
    return True

"""
Remove values from domain of xi that have no consistent value in xj
Returns True if we revised (removed something), False otherwise
"""
def revise(csp, xi, xj):
    
    revised = False
    to_remove = set()
    
    for x in csp.domains[xi]:
        # check if there's any value in Dj that's consistent with x
        found_consistent = False
        
        for y in csp.domains[xj]:
            # for our no back-to-back constraint: x and y must be different
            if x != y:
                found_consistent = True
                break
        
        # if no consistent value exists, remove x from Di
        if not found_consistent:
            to_remove.add(x)
            revised = True
    
    # remove the inconsistent values
    csp.domains[xi] -= to_remove
    return revised
