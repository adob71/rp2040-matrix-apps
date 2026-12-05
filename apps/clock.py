import time
import ws2812

HOUR_STEPS = 12                  # one full turn of the hour hand
SIM_STEPS_PER_SECOND = 12        # one simulated hour passes each real second
CHECK_MS = 10                    # check often enough for smooth steps
RED = (255, 0, 0)                # (R, G, B) hour hand
BLUE = (0, 0, 255)               # minute hand
WHITE = (255, 255, 255)          # center
CENTER = 12                      # pixel number of the center: row 2 * 5 + column 2

# Each hand: hour, then 5 rows where '#' = lit.
# The center is always lit white, so it is not drawn here.
HANDS = [
    ("12", [
        "..#..",
        "..#..",
        ".....",
        ".....",
        ".....",
    ]),
    ("1", [
        ".....",
        "...#.",
        ".....",
        ".....",
        ".....",
    ]),
    ("2", [
        "....#",
        "...#.",
        ".....",
        ".....",
        ".....",
    ]),
    ("3", [
        ".....",
        ".....",
        "...##",
        ".....",
        ".....",
    ]),
    ("4", [
        ".....",
        ".....",
        ".....",
        "...#.",
        ".....",
    ]),
    ("5", [
        ".....",
        ".....",
        ".....",
        "...#.",
        "....#",
    ]),
    ("6", [
        ".....",
        ".....",
        ".....",
        "..#..",
        "..#..",
    ]),
    ("7", [
        ".....",
        ".....",
        ".....",
        ".#...",
        ".....",
    ]),
    ("8", [
        ".....",
        ".....",
        ".....",
        ".#...",
        "#....",
    ]),
    ("9", [
        ".....",
        ".....",
        "##...",
        ".....",
        ".....",
    ]),
    ("10", [
        ".....",
        ".#...",
        ".....",
        ".....",
        ".....",
    ]),
    ("11", [
        "#....",
        ".#...",
        ".....",
        ".....",
        ".....",
    ]),
]


# Worked out once at startup, so the loop only looks them up.
hand_pixels = [[i for i, c in enumerate("".join(rows)) if c == "#"]   # pixel numbers (0-24)
               for hour, rows in HANDS]
hour_on = ws2812.pack(*RED)
minute_on = ws2812.pack(*BLUE)
center_on = ws2812.pack(*WHITE)


def show_clock(minute_step):
    frame = [ws2812.OFF] * 25
    hour_step = (minute_step // HOUR_STEPS) % 12
    for pixel in hand_pixels[hour_step]:
        frame[pixel] = hour_on
    for pixel in hand_pixels[minute_step % 12]:
        frame[pixel] = minute_on
    frame[CENTER] = center_on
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
