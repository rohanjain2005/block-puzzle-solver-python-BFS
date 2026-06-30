
# importing files and functions
import pygame
from main import(
    parse_layout,
    build_grid,
    solve_bfs
)



CELL = 80
GRID = 6
WIDTH = HEIGHT = CELL * GRID

# COLORS = {
#     "R": (220, 20, 60)
# }

# assigning different colors to different blocks
def color_for_block(block_id):
    if block_id == "R":
        return (220, 20, 60)  # red

    # generate color from character code
    seed = ord(block_id)
    return (
        (seed * 53) % 200 + 30,
        (seed * 97) % 200 + 30,
        (seed * 193) % 200 + 30,
    )

#designing grid
def draw_state(screen, state, blocks):
    screen.fill((30, 30, 30))

    # grid
    for i in range(GRID + 1):
        pygame.draw.line(screen, (80, 80, 80), (0, i*CELL), (WIDTH, i*CELL))
        pygame.draw.line(screen, (80, 80, 80), (i*CELL, 0), (i*CELL, HEIGHT))

    for block_id, r, c in state:
        block = blocks[block_id]
        # color = COLORS.get(block_id, (200, 200, 200))
        color = color_for_block(block_id)


        w = block.length * CELL if block.orientation == "H" else CELL
        h = block.length * CELL if block.orientation == "V" else CELL

        rect = pygame.Rect(c*CELL, r*CELL, w, h)
        pygame.draw.rect(screen, color, rect, border_radius=12)

# using the keyboard to control the states
def run_viewer(solution, blocks):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sliding Block Solver")

    clock = pygame.time.Clock()
    step = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    step = min(step + 1, len(solution) - 1)
                elif event.key == pygame.K_LEFT:
                    step = max(step - 1, 0)
                elif event.key == pygame.K_r:
                    step = 0
                elif event.key == pygame.K_ESCAPE:
                    running = False

        draw_state(screen, solution[step], blocks)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

# manual design layout here (!!!HAVE TO IMPROVE THIS)
def main ():
    layout = [
        "..DCCE",
        "..DF.E",
        "RRDF.E",
        "HAAA..",
        "HBBG..",
        "...G..",
    ]

    blocks, start_state = parse_layout(layout)
    solution = solve_bfs(start_state, blocks)

    run_viewer(solution, blocks)

if __name__ == "__main__":
    main()