import time
import ws2812

YELLOW = (8, 8, 0)   # (R, G, B) dim yellow, used as-is (level=1.0 means no extra scaling)

# Each face: its name, then 5 rows where '#' = lit.
FACES = [
    ("single", [               # one dot per eye
        ".....",
        ".#.#.",
        ".....",
        "#...#",
        ".###.",
    ]),
    ("double", [               # extra dot above each eye = raised eyebrows
        ".#.#.",
        ".#.#.",
        ".....",
        "#...#",
        ".###.",
    ]),
]

frames = {name: ws2812.build_frame(rows, YELLOW, level=1.0) for name, rows in FACES}

# (frame name, how long to hold it in ms)
SEQUENCE = [
    ("single", 1500),   # resting
    ("double",  200),   # quick raise
    ("single",  120),   # quick drop
    ("double",  200),   # second raise
    ("single",  120),
]

while True:
    for name, hold in SEQUENCE:
        ws2812.show(frames[name])
        time.sleep_ms(hold)
