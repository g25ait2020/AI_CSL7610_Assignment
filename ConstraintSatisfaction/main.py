# main.py
# Security Bot Scheduling - CSP Solver
# Author: Archie Kasliwal . Roll No. : g25ait2020


import time
from csp_problem import CSProblem
from backtracking import backtracking_search, demonstrate_mrv_steps
from inference import ac3
from utils import read_input, show_constraint_graph, verify_solution, save_results

def main():
    
    # Main function to solve the security bot scheduling problem
    
    
    print("="*70)
    print("SECURITY BOT SCHEDULING - CONSTRAINT SATISFACTION PROBLEM")
    print("="*70)
    
    # read problem from input file
    print("\nReading problem from input.txt...")
    variables, domains, constraints = read_input('input.txt')
    
    # display problem setup
    print("\nProblem Definition:")
    print(f"  Variables (Time Slots): {', '.join(variables)}")
    print(f"  Domain (Bots): {sorted(list(next(iter(domains.values()))))}")
    
    print("\nConstraints:")
    print("  1. No Back-to-Back: A bot cannot work two consecutive slots")
    print("  2. Maintenance Break: Bot C cannot work in Slot 4")
    print("  3. Minimum Coverage: Every bot must be used at least once")
    
    # show the constraint graph
    print(show_constraint_graph())
    
    # create the CSP
    csp = CSProblem(variables, domains, constraints)
    
    # demonstrate how MRV works (educational)
    demonstrate_mrv_steps(csp)
    
    # solve using backtracking with MRV and Forward Checking
    print("\n" + "="*70)
    print("SOLVING WITH BACKTRACKING + MRV + FORWARD CHECKING")
    print("="*70)
    
    # create fresh CSP for solving
    csp = CSProblem(variables, domains, constraints)
    
    print("\nSearching for solution...")
    start_time = time.time()
    solution = backtracking_search(csp, use_mrv=True, use_fc=True)
    time_taken = time.time() - start_time
    
    # display results
    print("\n" + "-"*70)
    print("RESULTS")
    print("-"*70)
    
    if solution:
        print("✓ Solution Found!\n")
        print("Final Schedule:")
        for slot in sorted(solution.keys(), key=lambda x: int(x[-1])):
            print(f"  {slot}: Bot {solution[slot]}")
        
        # verify constraints
        print("\nConstraint Verification:")
        verification = verify_solution(solution, csp)
        
        print(f"  No Back-to-Back: {'✓ SATISFIED' if verification['no_back_to_back'] else '✗ VIOLATED'}")
        print(f"  Bot C Maintenance: {'✓ SATISFIED' if verification['bot_c_maintenance'] else '✗ VIOLATED'}")
        print(f"  Minimum Coverage: {'✓ SATISFIED' if verification['minimum_coverage'] else '✗ VIOLATED'}")
        
        if verification['violations']:
            print("\n  Violations found:")
            for v in verification['violations']:
                print(f"    - {v}")
        else:
            print("\n  All constraints satisfied! ✓")
    else:
        print("✗ No solution found")
    
    # show performance metrics
    print("\nPerformance Metrics:")
    print(f"  Search Strategy: Backtracking")
    print(f"  Variable Ordering: Minimum Remaining Values (MRV)")
    print(f"  Inference: Forward Checking")
    print(f"  Assignments Tried: {csp.assignments_tried}")
    print(f"  Backtracks: {csp.backtracks}")
    print(f"  Forward Checking Operations: {csp.inferences_made}")
    print(f"  Time Taken: {time_taken:.6f} seconds")
    
    # test AC-3 algorithm
    print("\n" + "="*70)
    print("TESTING ARC CONSISTENCY (AC-3 ALGORITHM)")
    print("="*70)
    
    # create fresh CSP for AC-3
    csp_ac3 = CSProblem(variables, domains, constraints)
    
    print("\nInitial Domains:")
    for var in sorted(csp_ac3.variables, key=lambda x: int(x[-1])):
        print(f"  {var}: {sorted(csp_ac3.domains[var])}")
    
    print("\nRunning AC-3 algorithm...")
    is_consistent = ac3(csp_ac3)
    
    if is_consistent:
        print("Result: CSP is Arc-Consistent ✓")
        print("\nDomains after AC-3:")
        for var in sorted(csp_ac3.variables, key=lambda x: int(x[-1])):
            print(f"  {var}: {sorted(csp_ac3.domains[var])}")
        
        # check if AC-3 reduced the domains significantly
        reduced = False
        for var in variables:
            if len(csp_ac3.domains[var]) < len(csp_ac3.original_domains[var]):
                reduced = True
                break
        
        if reduced:
            print("\nAC-3 reduced the search space by eliminating inconsistent values!")
        else:
            print("\nAC-3 didn't reduce domains further (already arc-consistent)")
    else:
        print("Result: Inconsistency Detected ✗")
        print("No solution exists for this CSP")
    
    # save results to file
    print("\n" + "="*70)
    save_results('output.txt', csp, solution, time_taken)
    print("Results saved to output.txt")
    print("="*70)
    
    # summary
    if solution:
        print("\n✓ SUCCESS: Found valid schedule for security bots!")
        print(f"   Schedule: {' → '.join([f'{v}={solution[v]}' for v in sorted(solution.keys(), key=lambda x: int(x[-1]))])}")
    else:
        print("\n✗ No valid schedule found")

if __name__ == "__main__":
    main()
