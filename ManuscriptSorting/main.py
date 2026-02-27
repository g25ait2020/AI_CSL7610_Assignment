# main.py
# Main program to run search algorithms on the 8-puzzle problem (Question_1: Search Strategies)
# Author: Archie Kasliwal . Roll No. : g25ait2020

import time
from os import write

from utils import parse_input, write_results_summary
from uninformed_search import UninformedSearch
from informed_search import InformedSearch
from mem_bound_and_local_search import AdvancedSearch
from adversarial_search import AdversarialSearch

def main():
    # Main function
    # read the grid from input file
    print("Reading grid from input.txt...")
    start_state, goal_state = parse_input('input.txt')
    
    print("="*40)
    print("Manuscript Sorting Problem - Results")
    print("="*40)
    print("\nStart State:")
    print(start_state.get_board_string())
    print("\nGoal State:")
    print(goal_state.get_board_string())
    print("="*40)
    
    # store all results for comparison
    results = []
    results2 =[]
    # UNINFORMED SEARCH ALGORITHMS
    print("\n" + "="*40)
    print("PART A: UNINFORMED SEARCH")
    print("="*40)
    
    # a.BFS
    print("\n1. Running BFS...")
    solver = UninformedSearch(start_state, goal_state)
    result = solver.bfs()
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("BFS", "None", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("BFS", "None", False, [], 0, solver.explored_count, solver.time_taken))
    
    # b.DFS
    print("\n2. Running DFS...")
    solver = UninformedSearch(start_state, goal_state)
    result = solver.dfs()
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("DFS", "None", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("DFS", "None", False, [], 0, solver.explored_count, solver.time_taken))
    
    # INFORMED SEARCH ALGORITHMS
    print("\n" + "="*40)
    print("PART B: INFORMED SEARCH ")
    print("="*40)

    # a.Greedy BFS
    # Greedy with immediate appearance (no heuristic) (same as BFS)
    print("\n3a. Running Greedy Best-First ")
    solver = InformedSearch(start_state, goal_state)
    result = solver.greedy_best_first(0)
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("Greedy BFS", "None", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("Greedy BFS", "None", False, [], 0, solver.explored_count, solver.time_taken))
    # Greedy with h1
    print("\n3b. Running Greedy Best-First (h1 - Misplaced Tiles)...")
    solver = InformedSearch(start_state, goal_state)
    result = solver.greedy_best_first('h1')
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("Greedy BFS", "h1", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("Greedy BFS", "h1", False, [], 0, solver.explored_count, solver.time_taken))
    
    # Greedy with h2
    print("\n3c. Running Greedy Best-First (h2 - Manhattan Distance)...")
    solver = InformedSearch(start_state, goal_state)
    result = solver.greedy_best_first('h2')
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("Greedy BFS", "h2", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("Greedy BFS", "h2", False, [], 0, solver.explored_count, solver.time_taken))
    
    # b.A*
    # A* with h1
    print("\n4a. Running A* (h1 - Misplaced Tiles)...")
    solver = InformedSearch(start_state, goal_state)
    result = solver.a_star('h1')
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("A*", "h1", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("A*", "h1", False, [], 0, solver.explored_count, solver.time_taken))
    
    # A* with h2
    print("\n4b. Running A* (h2 - Manhattan Distance)...")
    solver = InformedSearch(start_state, goal_state)
    result = solver.a_star('h2')
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("A*", "h2", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("A*", "h2", False, [], 0, solver.explored_count, solver.time_taken))
    
    #  ADVANCED SEARCH ALGORITHMS
    print("\n" + "="*40)
    print("PART C: Memory-Bounded & Local Search")
    print("="*40)
    
    # a.IDA*
    # IDA* with h1
    print("\n5a. Running IDA* (h1)...")
    solver = AdvancedSearch(start_state, goal_state)
    result = solver.ida_star('h1')
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("IDA*", "h1", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("IDA*", "h1", False, [], 0, solver.explored_count, solver.time_taken))
    
    # IDA* with h2
    print("\n5b. Running IDA* (h2)...")
    solver = AdvancedSearch(start_state, goal_state)
    result = solver.ida_star('h2')
    if result:
        path, cost = result
        print(f"   ✓ Found solution!")
        print(f"   Path: {' -> '.join(path)}")
        print(f"   Cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("IDA*", "h2", True, path, cost, solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("IDA*", "h2", False, [], 0, solver.explored_count, solver.time_taken))
    
    # Simulated Annealing
    print("\n6. Running Simulated Annealing...")
    solver = AdvancedSearch(start_state, goal_state)
    result = solver.simulated_annealing()
    if result:
        path, cost = result
        print(f"   ✓ Found solution! (may not be optimal)")
        print(f"   Approximate cost: {cost} moves")
        print(f"   Explored: {solver.explored_count} states")
        print(f"   Time: {solver.time_taken:.6f} sec")
        results.append(("Simulated Annealing", "Temperature", True, path, cost, 
                       solver.explored_count, solver.time_taken))
    else:
        print("   ✗ No solution found")
        results.append(("Simulated Annealing", "Temperature", False, [], 0, 
                       solver.explored_count, solver.time_taken))
    
    #  ADVERSARIAL SEARCH ALGORITHMS
    print("\n" + "="*40)
    print("PART D: ADVERSARIAL SEARCH")
    print("="*40)
    
    # Minimax
    print("\n7. Running Minimax (depth=4)...")
    game = AdversarialSearch(start_state, goal_state)
    start_time = time.time()
    value, action = game.minimax(start_state, 0, 4, True)
    time_taken = time.time() - start_time
    print(f"   Best move: {action}")
    print(f"   Utility value: {value}")
    print(f"   Nodes evaluated: {game.nodes_evaluated}")
    print(f"   Time: {time_taken:.6f} sec")
    results2.append(("Minimax", action, value, game.nodes_evaluated,
                    time_taken))
    # Alpha-Beta Pruning
    print("\n8. Running Alpha-Beta Pruning (depth=4)...")
    game_ab = AdversarialSearch(start_state, goal_state)
    start_time = time.time()
    value_ab, action_ab = game_ab.alpha_beta(start_state, 0, 4, 
                                             float('-inf'), float('inf'), True)
    time_taken_ab = time.time() - start_time
    print(f"   Best move: {action_ab}")
    print(f"   Utility value: {value_ab}")
    print(f"   Nodes evaluated: {game_ab.nodes_evaluated}")
    print(f"   Branches pruned: {game_ab.pruned_count}")
    print(f"   Time: {time_taken_ab:.6f} sec")
    
    efficiency = ((game.nodes_evaluated - game_ab.nodes_evaluated) / game.nodes_evaluated * 100)
    print(f"   Efficiency gain from pruning: {efficiency:.2f}%")
    results2.append(("Alpha-Beta Pruning", action, value, game.nodes_evaluated,
                    time_taken))
    #  SUMMARY
    #print_results_summary(results)

    
    # Save results to file
    print("\nSaving results")
    with open('results.txt', 'w') as f:
        f.write("=" * 40 + "\n")
        f.write("Manuscript Sorting Problem - Results\n")
        f.write("="*40 + "\n")
        f.write("Start State:\n" + start_state.get_board_string() + "\n\n")
        f.write("Goal State:\n" + goal_state.get_board_string() + "\n")
        f.write("="*40 + "\n")
        
        for algo, heur, success, path, cost, explored, time_val in results:
            f.write(f"\nAlgorithm: {algo}\n")
            f.write(f"Heuristic: {heur}\n")
            f.write(f"Success: {'Yes' if success else 'No'}\n")
            if success:
                f.write(f"Path: {' -> '.join(path)}\n")
                f.write(f"Path Cost: {cost}\n")
            f.write(f"States Explored: {explored}\n")
            f.write(f"Time: {time_val:.6f} seconds\n")
            f.write("-"*40 + "\n")
        write_results_summary(results, f)

        for algo,action,value,nodes_evaluated,time_taken  in results2:
            f.write(f"\n   Algorithm: {algo}\n")
            f.write(f"   Best move: {action}\n")
            f.write(f"   Utility value: {value}\n")
            f.write(f"   Nodes evaluated: {nodes_evaluated}\n")
            f.write(f"   Time: {time_taken:.6f} sec\n")
            f.write("-" * 40 + "\n")
        f.write(f"  Efficiency gain from pruning: {efficiency:.2f}%")
    print("Check results.txt")

if __name__ == "__main__":
    main()
