import time
import ws2812
import touch

SYMBOL = "cross"             # the symbol to show: "crescent", "cross", "diya", "star", "sun" or "wheel"
COLOR = (160, 160, 160)      # (R, G, B) soft white

# Each symbol: its name, then 5 rows where 'X' = lit.
# Draw your own in the same way and set SYMBOL to its name.
SYMBOLS = [
    ("crescent", [
        "..XX.",
        ".XX..",
        "XX...",
        ".XX..",
        "..XX.",
    ]),
    ("cross", [
        "..X..",
        ".XXX.",
        "..X..",
        "..X..",
        "..X..",
    ]),
    ("diya", [
        "..X..",
        "..X..",
        "X...X",
        "XXXXX",
        ".XXX.",
    ]),
    ("star", [
        "..X..",
        "XXXXX",
        ".X.X.",
        "XXXXX",
        "..X..",
    ]),
    ("sun", [
        "X.X.X",
        ".XXX.",
        "XXXXX",
        ".XXX.",
        "X.X.X",
    ]),
    ("wheel", [
        ".XXX.",
        "X.X.X",
        "XXXXX",
        "X.X.X",
        ".XXX.",
    ]),
]

frames = [ws2812.BLANK,                                    # 0 = hidden
          ws2812.build_frame(dict(SYMBOLS)[SYMBOL], COLOR)]  # 1 = the symbol

index = 1                                     # start with the symbol shown
ws2812.show(frames[index])
pad = touch.Touch()                           # learns untouched levels: keep fingers off

while True:
    if pad.tapped():                          # touch to show or hide the symbol
        index = (index + 1) % len(frames)
        ws2812.show(frames[index])
    time.sleep_ms(touch.POLL_MS)
