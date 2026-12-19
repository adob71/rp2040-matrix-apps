import time
import math
import ws2812

TREE_COLOR = (0, 200, 0)      # (R, G, B) green branches
TRUNK_COLOR = (255, 64, 0)    # brown trunk: a dim red-orange on LEDs
TRUNK_LEVEL = 0.02            # trunk brightness, dimmer than the tree so it reads brown
STAR_COLOR = (255, 200, 80)   # yellow-white star
MIN_LEVEL = 0.02              # star brightness when dimmest (0.0 - 1.0)
MAX_LEVEL = 0.20              # star brightness when brightest (one pixel, so it can be brighter)
CYCLE_MS = 2000               # length of one glow cycle
STEP_MS = 40                  # time between brightness updates

# Each part: 5 rows where 'X' = lit.
TREE = [
    ".....",
    "..X..",
    ".XXX.",
    "XXXXX",
    ".....",
]
TRUNK = [
    ".....",
    ".....",
    ".....",
    ".....",
    "..X..",
]
STAR = 2                      # the star's pixel: row 0, column 2

# The tree and trunk never change, so combine them once.
tree = ws2812.build_frame(TREE, TREE_COLOR)
trunk = ws2812.build_frame(TRUNK, TRUNK_COLOR, TRUNK_LEVEL)
base = [t if t != ws2812.OFF else k for t, k in zip(tree, trunk)]

while True:
    start = time.ticks_ms()
    while True:
        elapsed = time.ticks_diff(time.ticks_ms(), start)
        if elapsed >= CYCLE_MS:
            break
        glow = (1 - math.cos(2 * math.pi * elapsed / CYCLE_MS)) / 2   # 0 -> 1 -> 0
        level = MIN_LEVEL + (MAX_LEVEL - MIN_LEVEL) * glow
        frame = list(base)
        frame[STAR] = ws2812.pack(*STAR_COLOR, level=level)
        ws2812.show(frame)
        time.sleep_ms(STEP_MS)
