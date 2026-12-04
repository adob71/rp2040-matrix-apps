import time
import random
import ws2812

SIZE = 5
CELLS = SIZE * SIZE
STEP_MS = 350        # time per generation
FILL = 0.4           # chance that a cell is alive in a new random start
LOOK_AHEAD = 30      # a start must still be changing after this many generations
MAX_GENS = 80        # safety limit per start (about 28 s)
SETTLE_GENS = 10     # generations to keep showing a pattern after it starts repeating

ALIVE = ws2812.pack(0, 0, 255)

# neighbours of every cell; edges wrap around (torus),
# so a glider that leaves one side comes back on the other
NEIGHBORS = [
    [((r + dr) % SIZE) * SIZE + (c + dc) % SIZE
     for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]
    for r in range(SIZE) for c in range(SIZE)
]

def step(board):
    new = []
    for i in range(CELLS):
        n = sum(board[j] for j in NEIGHBORS[i])
        new.append(1 if n == 3 or (board[i] and n == 2) else 0)
    return new

def lively(board):
    # most random starts die or freeze within ten generations, so only keep
    # the ones that are still changing after LOOK_AHEAD generations
    for _ in range(LOOK_AHEAD):
        if not any(board):
            return False
        board = step(board)
    return any(board) and step(board) != board

def random_board():
    while True:
        board = [1 if random.random() < FILL else 0 for _ in range(CELLS)]
        if lively(board):
            return board

def draw(board):
    ws2812.show([ALIVE if cell else ws2812.OFF for cell in board])

while True:
    board = random_board()
    seen = []
    settled = 0
    for _ in range(MAX_GENS):
        draw(board)
        time.sleep_ms(STEP_MS)
        if not any(board):
            break               # died out; next start
        if board in seen:
            settled += 1        # repeating: show a little longer, then move on
            if settled >= SETTLE_GENS:
                break
        else:
            seen.append(board)
        board = step(board)
