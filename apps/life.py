import time
import ws2812

SIZE = 5
CELLS = SIZE * SIZE
STEP_MS = 350        # time per generation
BLINKS = 5           # blinker cycles to show before starting over

ALIVE = ws2812.pack(0, 0, 255)

# The starting cells: 5 rows where '#' = alive.
# It runs for 21 generations, then settles as a blinker in the middle.
START = [
    "..#..",
    ".#..#",
    "#...#",
    "##.##",
    ".#...",
]

# neighbours of every cell; edges wrap around (torus)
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

def draw(board):
    ws2812.show([ALIVE if cell else ws2812.OFF for cell in board])

def show(board):
    draw(board)
    time.sleep_ms(STEP_MS)
    return step(board)

while True:
    board = [1 if ch == "#" else 0 for ch in "".join(START)]
    while step(step(board)) != board:   # until it starts flipping
        board = show(board)
    for _ in range(BLINKS * 2):         # vertical + horizontal = one blink
        board = show(board)
