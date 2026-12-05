import time
import ws2812
import touch

DEBUG = False                  # True prints touch values over USB serial

RED = (255, 0, 0)   # (R, G, B)

# The flag: 5 rows where '#' = lit.
FLAG = [
    ".#...",
    ".##..",
    ".###.",
    ".##..",
    ".#...",
]

frames = [ws2812.BLANK,                       # 0 = blank
          ws2812.build_frame(FLAG, RED)]      # 1 = red flag

index = 1                                     # start with the flag raised
ws2812.show(frames[index])
pad = touch.Touch(debug=DEBUG)                # learns untouched levels: keep fingers off

while True:
    if pad.tapped():
        index = (index + 1) % len(frames)
        ws2812.show(frames[index])
    time.sleep_ms(touch.POLL_MS)
