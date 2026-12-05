import time
import ws2812

HOUR_STEPS = 12                  # one full turn of the hour hand
SIM_STEPS_PER_SECOND = 12        # one simulated hour passes each real second
CHECK_MS = 10                    # check often enough for smooth steps
RED = (255, 0, 0)
BLUE = (0, 0, 255)
# One hand per block: 5 rows ('#' = lit), from 12 o'clock round to 11.
# 'o' marks the center, which is always lit white.
HANDS = [
    [                            # 12
        "..#..",
        "..#..",
        "..o..",
        ".....",
        ".....",
    ],
    [                            # 1
        ".....",
        "...#.",
        "..o..",
        ".....",
        ".....",
    ],
    [                            # 2
        "....#",
        "...#.",
        "..o..",
        ".....",
        ".....",
    ],
    [                            # 3
        ".....",
        ".....",
        "..o##",
        ".....",
        ".....",
    ],
    [                            # 4
        ".....",
        ".....",
        "..o..",
        "...#.",
        ".....",
    ],
    [                            # 5
        ".....",
        ".....",
        "..o..",
        "...#.",
        "....#",
    ],
    [                            # 6
        ".....",
        ".....",
        "..o..",
        "..#..",
        "..#..",
    ],
    [                            # 7
        ".....",
        ".....",
        "..o..",
        ".#...",
        ".....",
    ],
    [                            # 8
        ".....",
        ".....",
        "..o..",
        ".#...",
        "#....",
    ],
    [                            # 9
        ".....",
        ".....",
        "##o..",
        ".....",
        ".....",
    ],
    [                            # 10
        ".....",
        ".#...",
        "..o..",
        ".....",
        ".....",
    ],
    [                            # 11
        "#....",
        ".#...",
        "..o..",
        ".....",
        ".....",
    ],
]


def hand_pixels(step):
    # Pixel numbers (0-24) of the '#' in this hand's rows.
    return [i for i, c in enumerate("".join(HANDS[step % 12])) if c == "#"]


def show_clock(minute_step):
    frame = [ws2812.OFF] * 25
    hour_step = (minute_step // HOUR_STEPS) % 12
    for pixel in hand_pixels(hour_step):
        frame[pixel] = ws2812.pack(*RED)
    for pixel in hand_pixels(minute_step):
        frame[pixel] = ws2812.pack(*BLUE)
    frame[12] = ws2812.pack(255, 255, 255)
    ws2812.show(frame)


minute_step = 0
last_check = time.ticks_ms()
step_phase = 0
show_clock(minute_step)

while True:
    now = time.ticks_ms()
    elapsed = time.ticks_diff(now, last_check)
    last_check = now
    step_phase += elapsed * SIM_STEPS_PER_SECOND
    steps = step_phase // 1000
    step_phase %= 1000
    if steps:
        minute_step = (minute_step + steps) % (HOUR_STEPS * HOUR_STEPS)
        show_clock(minute_step)
    time.sleep_ms(CHECK_MS)
