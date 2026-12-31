import time
import ws2812
import touch

COLOR = (255, 30, 0)       # (R, G, B) tomato red for the focus minutes: no blue, a little green
BREAK_COLOR = (0, 255, 0)  # green for the break minutes
LEVEL = 0.04               # brightness of the minutes still to come: soft on the eyes
BLINK_LEVEL = 0.08         # brightness of the blinking LED, so it stands out
MINUTE_MS = 60_000         # one LED goes out per minute
FOCUS_MINUTES = 25         # all 25 LEDs
BREAK_MINUTES = 5          # the top row
BLINK_MS = 1000            # the next LED to go out blinks once per second
FLASHES = 3                # times the finished LEDs flash before the next part starts
FLASH_MS = BLINK_MS // 2   # time the LEDs are on, then off: the same pace as the blinking LED

# One cycle: focus, flash, break, flash, then focus again. A touch starts a new focus.
FOCUS_MS = FOCUS_MINUTES * MINUTE_MS
BREAK_MS = BREAK_MINUTES * MINUTE_MS
FLASH_TOTAL_MS = FLASHES * 2 * FLASH_MS
BREAK_START_MS = FOCUS_MS + FLASH_TOTAL_MS
CYCLE_MS = BREAK_START_MS + BREAK_MS + FLASH_TOTAL_MS


def leds(color, level):
    return ws2812.pack(color[0], color[1], color[2], level)


# Built once, so the loop only looks them up.
focus_on = leds(COLOR, LEVEL)
focus_blink = leds(COLOR, BLINK_LEVEL)
break_on = leds(BREAK_COLOR, LEVEL)
break_blink = leds(BREAK_COLOR, BLINK_LEVEL)
focus_full = [focus_on] * FOCUS_MINUTES + [ws2812.OFF] * (25 - FOCUS_MINUTES)
break_full = [break_on] * BREAK_MINUTES + [ws2812.OFF] * (25 - BREAK_MINUTES)


def countdown_frame(elapsed, minutes, on, blink_on):
    gone = elapsed // MINUTE_MS                # LEDs already out, from the top left
    lit = elapsed % BLINK_MS < BLINK_MS // 2   # on for the first half of each second
    return ([ws2812.OFF] * gone + [blink_on if lit else ws2812.OFF]
            + [on] * (minutes - 1 - gone) + [ws2812.OFF] * (25 - minutes))


def flash_frame(elapsed, full):
    return full if elapsed // FLASH_MS % 2 == 0 else ws2812.BLANK


def frame_at(t):
    # t = time since the start of the current cycle
    if t < FOCUS_MS:
        return countdown_frame(t, FOCUS_MINUTES, focus_on, focus_blink)
    if t < BREAK_START_MS:
        return flash_frame(t - FOCUS_MS, focus_full)
    if t < BREAK_START_MS + BREAK_MS:
        return countdown_frame(t - BREAK_START_MS, BREAK_MINUTES, break_on, break_blink)
    return flash_frame(t - BREAK_START_MS - BREAK_MS, break_full)


start = time.ticks_ms()                    # starts right away
ws2812.show(frame_at(0))
pad = touch.Touch()                        # about a second: keep fingers off the pads

while True:
    now = time.ticks_ms()
    if pad.tapped():                       # a touch starts a new 25 minutes at any time
        start = now
    t = time.ticks_diff(now, start)
    if t >= CYCLE_MS:                      # next cycle: move the start, so it runs for days
        start = time.ticks_add(start, CYCLE_MS)
        t -= CYCLE_MS
    ws2812.show(frame_at(t))
    time.sleep_ms(touch.POLL_MS)
