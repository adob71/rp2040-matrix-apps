import time
import ws2812

# Shows the board's own clock, which starts at 00:00 when the board is powered on.
# Power it on at 12:00 (noon or midnight) and it shows the real time. It keeps
# running when you switch apps; RESET or unplugging starts it at 00:00 again.

CHECK_MS = 1000                  # how often to read the board's clock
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


def show_clock(hour, minute):
    frame = [ws2812.OFF] * 25
    for pixel in hand_pixels[hour % 12]:          # the hour hand moves every hour
        frame[pixel] = hour_on
    for pixel in hand_pixels[minute // 5]:        # the minute hand moves every 5 minutes
        frame[pixel] = minute_on
    frame[CENTER] = center_on
    ws2812.show(frame)


shown = None
while True:
    hour, minute = time.localtime()[3:5]
    if (hour % 12, minute // 5) != shown:         # draw only when a hand moves
        shown = (hour % 12, minute // 5)
        show_clock(hour, minute)
    time.sleep_ms(CHECK_MS)
