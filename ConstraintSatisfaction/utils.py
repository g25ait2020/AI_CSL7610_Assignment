# utils.py
# Utility functions for the CSP solver

from csp_problem import CSProblem

def read_input(filename):
    """
    Read and parse the input file
    Returns variables, domains, and constraints
    """
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    
    variables = []
    domain_values = set()
    constraints = {
        'no_back_to_back': True,
        'bot_c_maintenance': True,
        'minimum_coverage': True
    }
    
    for line in lines:
        # parse variables
        if 'Variables' in line or 'variables' in line:
            parts = line.split(':')
            if len(parts) > 1:
                var_str = parts[1].strip()
                # remove brackets and split by comma
                var_str = var_str.replace('{', '').replace('}', '')
                variables = [v.strip() for v in var_str.split(',')]
        
        # parse domain
        elif 'Domain' in line or 'Bots' in line or 'bots' in line:
            parts = line.split(':')
            if len(parts) > 1:
                domain_str = parts[1].strip()
                domain_str = domain_str.replace('{', '').replace('}', '')
                domain_values = set(b.strip() for b in domain_str.split(','))
    
    # if parsing failed, use defaults
    if not variables:
        variables = ['Slot1', 'Slot2', 'Slot3', 'Slot4']
    
    if not domain_values:
        domain_values = {'A', 'B', 'C'}
    
    # create domains for each variable
    # Slot4 can't have Bot C (maintenance constraint)
    domains = {}
    for var in variables:
        if var == 'Slot4':
            domains[var] = domain_values - {'C'}  # remove C
        else:
            domains[var] = domain_values.copy()
    
    return variables, domains, constraints


def show_constraint_graph():
    # Display a visual representation of the constraint graph
    graph = """
    CONSTRAINT GRAPH VISUALIZATION:
    
    Variables (Nodes): Slot1, Slot2, Slot3, Slot4
    
    Edges represent the "No Back-to-Back" constraint:
    
         Slot1 ═════ Slot2 ═════ Slot3 ═════ Slot4
                (≠)         (≠)         (≠)
    
    Where (≠) means adjacent slots must have different bots.
    
    Additional Constraints:
    • Slot4 domain restricted: Cannot assign Bot C (maintenance)
    • Global constraint: All three bots {A, B, C} must be used
    """
    return graph


def verify_solution(solution, csp):
    
    # Verify that a solution satisfies all constraints
    # Returns dict with constraint satisfaction status
    
    results = {
        'no_back_to_back': True,
        'bot_c_maintenance': True,
        'minimum_coverage': True,
        'violations': []
    }
    
    # Check no back-to-back constraint
    for i in range(1, 4):
        slot1 = f'Slot{i}'
        slot2 = f'Slot{i+1}'
        if solution[slot1] == solution[slot2]:
            results['no_back_to_back'] = False
            results['violations'].append(f"{slot1} and {slot2} both have Bot {solution[slot1]}")
    
    # Check Bot C maintenance
    if solution['Slot4'] == 'C':
        results['bot_c_maintenance'] = False
        results['violations'].append("Bot C assigned to Slot4 (maintenance break)")
    
    # Check minimum coverage
    bots_used = set(solution.values())
    if bots_used != {'A', 'B', 'C'}:
        results['minimum_coverage'] = False
        missing = {'A', 'B', 'C'} - bots_used
        results['violations'].append(f"Not all bots used. Missing: {missing}")
    
    return results


def save_results(filename, csp, solution, time_taken):
    # Save results to output file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("SECURITY BOT SCHEDULING - CSP SOLUTION\n")
        f.write("="*70 + "\n\n")
        
        f.write("Problem Setup:\n")
        f.write(f"Variables: {', '.join(csp.variables)}\n")
        f.write(f"Bots Available: A, B, C\n\n")
        
        f.write("Constraints:\n")
        f.write("1. No Back-to-Back: Bot cannot work consecutive slots\n")
        f.write("2. Maintenance: Bot C cannot work Slot 4\n")
        f.write("3. Coverage: All bots must be used at least once\n\n")
        
        f.write("-"*70 + "\n")
        
        if solution:
            f.write("STATUS: Solution Found ✓\n\n")
            f.write("Final Schedule:\n")
            for slot in sorted(solution.keys(), key=lambda x: int(x[-1])):
                f.write(f"  {slot}: Bot {solution[slot]}\n")
            
            f.write("\n")
            verification = verify_solution(solution, csp)
            f.write("Constraint Verification:\n")
            f.write(f"  No Back-to-Back: {'PASS ✓' if verification['no_back_to_back'] else 'FAIL ✗'}\n")
            f.write(f"  Bot C Maintenance: {'PASS ✓' if verification['bot_c_maintenance'] else 'FAIL ✗'}\n")
            f.write(f"  Minimum Coverage: {'PASS ✓' if verification['minimum_coverage'] else 'FAIL ✗'}\n")
        else:
            f.write("STATUS: No Solution Found ✗\n")
        
        f.write("\n" + "-"*70 + "\n")
        f.write("Performance Metrics:\n")
        f.write(f"  Algorithm: Backtracking with MRV + Forward Checking\n")
        f.write(f"  Assignments Tried: {csp.assignments_tried}\n")
        f.write(f"  Backtracks: {csp.backtracks}\n")
        f.write(f"  Inferences: {csp.inferences_made}\n")
        f.write(f"  Time: {time_taken:.6f} seconds\n")
