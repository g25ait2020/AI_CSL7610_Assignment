# utils.py
# Helper functions for the puzzle solver

from grid_state import PuzzleState

def parse_input(filename):
    
    # Read the input file and extract start and goal states
    # Format: Start state: 1 2 3; B 4 6; 7 5 8
    
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    # find the start state line
    start_line = None
    goal_line = None
    
    for line in lines:
        if 'Start' in line or 'start' in line:
            start_line = line
        if 'Goal' in line or 'goal' in line:
            goal_line = line
    
    # parse start state
    start_str = start_line.split(':')[1].strip()
    start_rows = start_str.split(';')
    
    # parse goal state
    goal_str = goal_line.split(':')[1].strip()
    goal_rows = goal_str.split(';')
    
    def create_board(row_strings):
        # Convert string rows to board matrix
        board = []
        for row_str in row_strings:
            row = []
            elements = row_str.strip().split()
            for elem in elements:
                if elem.isdigit():
                    row.append(int(elem))
                elif elem == 'B':
                    row.append('B')
            if row:
                board.append(row)
        return board
    
    start_board = create_board(start_rows)
    goal_board = create_board(goal_rows)
    
    return PuzzleState(start_board), PuzzleState(goal_board)




def write_results_summary(results, file_obj):
    """
    Writes the performance summary into an already opened file.
    """

    file_obj.write("\n")
    file_obj.write("=" * 60 + "\n")
    file_obj.write("PERFORMANCE SUMMARY\n")
    file_obj.write("=" * 60 + "\n\n")

    header = "{:<25} {:<15} {:<10} {:<15} {:<20} {:<20}".format(
        "Algorithm", "Heuristic", "Success", "Path Cost", "States Explored", "Time"
    )

    file_obj.write(header + "\n")
    file_obj.write("-" * 100 + "\n")

    for algo, heur, success, path, cost, explored, time_val in results:
        status = "Yes" if success else "No"

        row = "{:<25} {:<15} {:<10} {:<15} {:<20} {:<20}".format(
            algo,
            heur,
            status,
            cost if success else "N/A",
            explored,
            round(time_val,5)
        )

        file_obj.write(row + "\n")

    file_obj.write("=" * 100 + "\n")

