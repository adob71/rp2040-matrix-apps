import time
import ws2812
import touch

DEBUG = False                  # True prints touch values and the avatar number over USB serial

# Colors by name. Add your own: "name": (R, G, B)
COLORS = {
    "cyan": (135, 222, 230),
    "yellow": (255, 235, 0),
    "gold": (255, 170, 0),
}

# Each avatar: color name, then 5 rows where 'X' = lit.
AVATARS = [
    # polawarsaw
    ("cyan", [
        "X.X.X",
        "..X..",
        "..X..",
        ".XXX.",
        "X...X",
    ]),
    # ebenupton
    ("gold", [
        ".XXX.",
        "..X..",
        ".XXX.",
        "..X..",
        "XX.XX",
    ]),
    # adob71
    ("yellow", [
        ".XXX.",
        "X.X.X",
        ".....",
        ".X.X.",
        ".XXX.",
    ]),
]

frames = [ws2812.build_frame(rows, COLORS[name]) for name, rows in AVATARS]

index = 0                             # start with the first avatar
ws2812.show(frames[index])
pad = touch.Touch(debug=DEBUG)        # learns untouched levels: keep fingers off

while True:
    if pad.tapped():
        index = (index + 1) % len(frames)
        ws2812.show(frames[index])
        if DEBUG:
            print("avatar", index)

    time.sleep_ms(touch.POLL_MS)
