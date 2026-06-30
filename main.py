BOARD_SIZE = 6 

# creating block object
from dataclasses import dataclass
@dataclass(frozen=True)
class Block:
    id: str
    orientation: str
    length: int

    def __post_init__(self):
        if not (1<= self.length <= 6):
            raise ValueError("length must not exceed the board itself")
        
        if self.orientation not in ("H", "V"):
            raise ValueError("Orientation must be 'H' or 'V'")
        
# function to read the input state of the game
def parse_layout(layout):
    cells = {}

    for r, row in enumerate(layout):
        for c, ch in enumerate(row):
            if ch == ".":
                continue
            cells.setdefault(ch, []).append((r, c))

    blocks = {}
    state = []

    for block_id, positions in cells.items():
        rows = [r for r,_ in positions]
        columns = [c for _,c in positions]

        if len(set(rows)) == 1:
            orientation = "H"
            length = len(columns)
            start_r = rows[0]
            start_c = min(columns)

        elif len(set(columns)) == 1:
            orientation = "V"
            length = len(rows)
            start_r = min(rows)
            start_c = columns[0]
        
        else:
            raise ValueError("invalid blocks")
    
        blocks[block_id] = Block(block_id, orientation, length)
        state.append((block_id, start_r, start_c))

    return blocks, tuple(sorted(state))

# used to visualise the state
def build_grid(state, blocks):
    grid = [["." for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

    for block_id, r, c in state:
        block = blocks[block_id]
        for i in range(block.length):
            if block.orientation == "H":
                grid[r][c+i] = block_id
            elif block.orientation == "V":
                grid[r+i][c] = block_id

    return grid

# used to print the grid
def print_grid(grid):
    for row in grid:
        print(" ".join(row))
    print()


# layout = [
#     "AA.BCC",
#     "D..B..",
#     "DRRB.E",
#     "..FGGE",
#     "HHF..E",
#     "..F...",
# ]
# blocks, state = parse_layout(layout)

# used for movement of blocks
def move_block(state, block_id, new_r, new_c):
    new_state = []
    for bid, r, c in state:
        if bid == block_id:
            new_state.append((bid, new_r, new_c))
        else:
            new_state.append((bid, r, c))
    return tuple(sorted(new_state))

# used to get next possible step states
def get_next_states(state, blocks):
    grid = build_grid(state, blocks)
    next_states = []

    for block_id, r, c in state:
        block = blocks[block_id]

        if block.orientation == "H":
            
            # move left
            step = 1
            while c - step >= 0 and grid[r][c - step] == ".":
                next_states.append(
                    move_block(state, block_id, r, c - step)
                )
                step += 1

            # move right
            step = 1
            while c + block.length -1 +step < BOARD_SIZE and grid[r][c + block.length -1 +step] == ".":
                next_states.append(
                    move_block(state, block_id, r, c + step)
                )
                step+=1

        else:
            
            #move up
            step = 1
            while r - step >= 0 and grid[r-step][c] == ".":
                next_states.append(
                    move_block(state, block_id, r - step, c)
                )
                step+=1

            #move down
            step = 1
            while r + block.length -1 +step < BOARD_SIZE and grid[r + block.length -1 +step][c] == ".":
                next_states.append(
                    move_block(state, block_id, r+step, c)
                )
                step+=1

    return next_states

# checks if solution reached
def is_goal(state, blocks):
    for block_id, r, c in state:
        if block_id == "R":
            block = blocks["R"]
            return c + block.length == BOARD_SIZE
    return False


# BFS (Breadth first Search)
from collections import deque

def solve_bfs(start_state, blocks):
    queue = deque()
    visited = set()

    queue.append((start_state, [start_state]))
    visited.add(start_state)

    while queue:

        state, path = queue.popleft()

        if is_goal(state, blocks):
            return path
        
        for next_state in get_next_states(state, blocks):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [next_state]))

    return None


# import time
# def animated_states(states, blocks, delay=0.5):
#     for state in states:
#         grid = build_grid(state, blocks)
#         print_grid(grid)
#         time.sleep(delay)

# solution = solve_bfs(state, blocks)

# if solution:
#     print(f"solved in {len(solution) - 1} moves\n")
#     animated_states(solution, blocks)
# else:
#     print("No solution found")


print("RUN UI FILE INSTEAD")