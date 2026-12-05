import time
import ws2812
import touch

DEBUG = False                  # True prints touch values and the identicon number over USB serial

# Colors by name. Add your own: "name": (R, G, B)
COLORS = {
    "cyan": (135, 222, 230),
    "yellow": (255, 235, 0),
    "red": (255, 40, 0),
    "mint": (172, 222, 150),
    "green": (168, 218, 105),
    "gold": (255, 170, 0),
    "white": (220, 220, 220),
}

# Each identicon: color name, then 5 rows where '#' = lit.
# To add your own, copy a block and change the dots and the color.
IDENTICONS = [
    ("cyan", [
        "#.#.#",
        "..#..",
        "..#..",
        ".###.",
        "#...#",
    ]),
    ("yellow", [
        ".###.",
        "#.#.#",
        ".....",
        ".#.#.",
        ".###.",
    ]),
    ("red", [
        "#...#",
        "##.##",
        "#####",
        "..#..",
        "##.##",
    ]),
    ("mint", [
        ".....",
        "##.##",
        ".....",
        "#####",
        "..#..",
    ]),
    ("green", [
        ".#.#.",
        ".#.#.",
        "#####",
        ".....",
        "##.##",
    ]),
    ("gold", [
        ".###.",
        "..#..",
        ".###.",
        "..#..",
        "##.##",
    ]),
    ("white", [
        "..#..",
        ".###.",
        "..#..",
        "..#..",
        "..#..",
    ]),
]

frames = [ws2812.build_frame(rows, COLORS[name]) for name, rows in IDENTICONS]

index = 0                             # start with the first identicon
ws2812.show(frames[index])
pad = touch.Touch(debug=DEBUG)        # learns untouched levels: keep fingers off

while True:
    if pad.tapped():
        index = (index + 1) % len(frames)
        ws2812.show(frames[index])
        if DEBUG:
            print("identicon", index)

    time.sleep_ms(touch.POLL_MS)
