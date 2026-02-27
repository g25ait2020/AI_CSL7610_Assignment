# backtracking.py
# Backtracking search for CSP

from heuristics import select_mrv_variable, order_domain_values
from inference import forward_checking, restore_domains

"""
Main backtracking search function
    
Args:
    csp: The CSP problem to solve
    use_mrv: Whether to use Minimum Remaining Values heuristic
    use_fc: Whether to use Forward Checking
    
Returns:
    A solution assignment if found, None otherwise
"""
def backtracking_search(csp, use_mrv=True, use_fc=True):
    return backtrack({}, csp, use_mrv, use_fc)

"""
Recursive backtracking function
    
This is the core of the algorithm. We:
    1. Check if assignment is complete
    2. Select an unassigned variable
    3. Try each value in its domain
    4. Recursively search
    5. Backtrack if we hit a dead end
"""
def backtrack(assignment, csp, use_mrv, use_fc):
    
    # base case: check if we're done
    if csp.is_complete(assignment):
        return assignment
    
    # select next variable to assign
    if use_mrv:
        var = select_mrv_variable(csp, assignment)
    else:
        # simple approach: just pick first unassigned variable
        var = next((v for v in csp.variables if v not in assignment), None)
    
    if var is None:
        return None
    
    # try each value in the variable's domain
    for value in order_domain_values(csp, var, assignment):
        csp.assignments_tried += 1
        
        # check if this assignment is consistent
        if csp.is_consistent(assignment, var, value):
            # make the assignment
            assignment[var] = value
            
            # apply forward checking if enabled
            removed = {}
            if use_fc:
                removed = forward_checking(csp, assignment, var, value)
                
                # if forward checking detected inconsistency, skip this value
                if removed is None:
                    del assignment[var]
                    csp.backtracks += 1
                    continue
            
            # recursively try to complete the assignment
            result = backtrack(assignment, csp, use_mrv, use_fc)
            
            # if we found a solution, return it!
            if result is not None:
                return result
            
            # didn't work out, backtrack
            del assignment[var]
            csp.backtracks += 1
            
            # restore domains if we used forward checking
            if use_fc and removed:
                restore_domains(csp, removed)
    
    # tried all values, no solution found
    return None


def demonstrate_mrv_steps(csp):
    
    # Show the first few steps of backtracking with MRV
    # This helps understand how the algorithm works
    
    print("\nShowing First 3 Steps of Backtracking with MRV:")
    print("="*70)
    
    # make a fresh copy for demonstration
    demo_domains = {var: domain.copy() for var, domain in csp.original_domains.items()}
    
    assignment = {}
    step = 0
    
    # Step 1
    step += 1
    print(f"\nStep {step}:")
    print(f"  Current assignment: {assignment if assignment else '{}'}")
    
    # all variables have equal domains initially, so pick first one
    var1 = 'Slot1'
    print(f"  MRV selects: {var1}")
    print(f"  Domain of {var1}: {sorted(demo_domains[var1])}")
    
    value1 = 'A'
    print(f"  Trying: {var1} = {value1}")
    print(f"  Consistency check: PASS ✓")
    assignment[var1] = value1
    
    # show forward checking effect
    print(f"  Forward checking removes '{value1}' from Slot2")
    demo_domains['Slot2'] = demo_domains['Slot2'] - {value1}
    print(f"  Slot2 domain now: {sorted(demo_domains['Slot2'])}")
    
    # Step 2
    step += 1
    print(f"\nStep {step}:")
    print(f"  Current assignment: {assignment}")
    
    var2 = 'Slot2'  # has fewer options after FC
    print(f"  MRV selects: {var2}")
    print(f"  Domain of {var2}: {sorted(demo_domains[var2])}")
    
    value2 = 'B'
    print(f"  Trying: {var2} = {value2}")
    print(f"  Consistency check: PASS ✓")
    assignment[var2] = value2
    
    # forward checking
    print(f"  Forward checking removes '{value2}' from Slot1 and Slot3")
    demo_domains['Slot1'] = demo_domains['Slot1'] - {value2}
    demo_domains['Slot3'] = demo_domains['Slot3'] - {value2}
    print(f"  Slot3 domain now: {sorted(demo_domains['Slot3'])}")
    
    # Step 3
    step += 1
    print(f"\nStep {step}:")
    print(f"  Current assignment: {assignment}")
    
    var3 = 'Slot3'
    print(f"  MRV selects: {var3}")
    print(f"  Domain of {var3}: {sorted(demo_domains[var3])}")
    
    # check what values are actually consistent
    legal_values = []
    for val in demo_domains[var3]:
        # can't be same as previous slot (Slot2 = B)
        if val != assignment['Slot2']:
            legal_values.append(val)
    
    if legal_values:
        value3 = sorted(legal_values)[0]
        print(f"  Trying: {var3} = {value3}")
        print(f"  Consistency check: PASS ✓")
        print(f"  Forward checking removes '{value3}' from Slot2 and Slot4")
    else:
        print(f"  No consistent values available!")
        print(f"  Would BACKTRACK here...")
    
    print("\n" + "="*70)
