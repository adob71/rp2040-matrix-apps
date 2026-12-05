import time
import ws2812
import touch

DEBUG = False                  # True prints touch values and the face number over USB serial

# Colors by name. Add your own: "name": (R, G, B)
COLORS = {
    "green": (0, 255, 0),
    "yellow": (255, 255, 0),
    "red": (255, 0, 0),
}

# Each face: color name, then 5 rows where '#' = lit.
FACES = [
    ("green", [                # smile
        ".....",
        ".#.#.",
        ".....",
        "#...#",
        ".###.",
    ]),
    ("yellow", [               # neutral
        ".....",
        ".#.#.",
        ".....",
        "#####",
        ".....",
    ]),
    ("red", [                  # frown
        ".....",
        ".#.#.",
        ".....",
        ".###.",
        "#...#",
    ]),
]

frames = [ws2812.build_frame(rows, COLORS[name]) for name, rows in FACES]

index = 0                             # start with the smile
ws2812.show(frames[index])
pad = touch.Touch(debug=DEBUG)        # learns untouched levels: keep fingers off

while True:
    if pad.tapped():
        index = (index + 1) % len(frames)
        ws2812.show(frames[index])
        if DEBUG:
            print("face", index)

    time.sleep_ms(touch.POLL_MS)
