import time
import ws2812
import touch

# Each status shows as one color on all 25 LEDs.
GREEN = (0, 255, 0)      # (R, G, B)
YELLOW = (255, 235, 0)
RED = (255, 0, 0)
OFF = (0, 0, 0)          # all LEDs off

# The statuses, in the order a touch steps through them, and the color that shows each one.
STATES = [
    ("free", GREEN),
    ("busy", YELLOW),
    ("do_not_disturb", RED),
    ("off", OFF),
]

FIRST_STATE = "free"

# Built once, so the loop only looks them up.
frames = {name: [ws2812.pack(*color)] * 25 for name, color in STATES}
order = [name for name, color in STATES]

state = FIRST_STATE
ws2812.show(frames[state])
pad = touch.Touch()                   # learns untouched levels: keep fingers off

while True:
    if pad.tapped():                  # a touch moves to the next status
        state = order[(order.index(state) + 1) % len(order)]
        ws2812.show(frames[state])
    time.sleep_ms(touch.POLL_MS)
