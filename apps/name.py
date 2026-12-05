import time
import ws2812
import text

TEXT = "MATRIX"            # the word to show, one letter at a time
COLOR = (160, 160, 160)    # (R, G, B) soft white

DELAY_MS = 200             # time each letter is shown
GAP_MS = 40                # dark pause between letters
END_MS = 400               # extra pause after the whole word

# One frame per letter, at the same brightness as the other apps
frames = [text.build_frame(ch, COLOR, level=ws2812.BRIGHTNESS) for ch in TEXT]

while True:
    for frame in frames:
        ws2812.show(frame)
        time.sleep_ms(DELAY_MS)

        ws2812.show(ws2812.BLANK)
        time.sleep_ms(GAP_MS)

    time.sleep_ms(END_MS)
