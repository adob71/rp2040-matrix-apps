import time
import ws2812
import touch

COLOR = (255, 30, 0)       # (R, G, B) tomato red: no blue, a little green
LEVEL = 0.04               # brightness of the minutes still to come: soft on the eyes
BLINK_LEVEL = 0.08         # brightness of the blinking LED, so it stands out
DONE_COLOR = (0, 255, 0)   # green tick when the time is up
MINUTE_MS = 60_000         # one LED goes out per minute: 25 LEDs = 25 minutes
BLINK_MS = 1000            # the next LED to go out blinks once per second
FLASHES = 3                # times the tick flashes when the time is up, the last one stays on: 3 like the touches to restart
FLASH_MS = BLINK_MS // 2   # time the tick is on, then off: the same pace as the blinking LED
# After the tick stays on:
# Touches      Restarted?
# 1            no
# 2            no
# 3 within 3 s yes
RESTART_TAPS = 3           # touches needed to start again once the time is up, so one by accident does nothing
RESTART_WINDOW_MS = 3000   # ... all within this time

TOTAL_MS = 25 * MINUTE_MS
FLASH_END_MS = TOTAL_MS + (FLASHES * 2 - 1) * FLASH_MS   # ends on the last flash, which stays

# The tick: 5 rows where 'X' = lit.
TICK = [
    ".....",
    "....X",
    "...X.",
    "X.X..",
    ".X...",
]

# Built once, so the loop only looks them up.
on = ws2812.pack(COLOR[0], COLOR[1], COLOR[2], LEVEL)
blink_on = ws2812.pack(COLOR[0], COLOR[1], COLOR[2], BLINK_LEVEL)
tick = ws2812.build_frame(TICK, DONE_COLOR)


def countdown_frame(elapsed):
    gone = elapsed // MINUTE_MS            # LEDs already out, from the top left
    lit = elapsed % BLINK_MS < BLINK_MS // 2   # on for the first half of each second
    return [ws2812.OFF] * gone + [blink_on if lit else ws2812.OFF] + [on] * (24 - gone)


start = time.ticks_ms()                    # starts right away
ws2812.show(countdown_frame(0))
pad = touch.Touch()                        # about a second: keep fingers off the pads
finished = False
taps = 0                                   # touches counted towards a restart
first_tap = start

while True:
    now = time.ticks_ms()
    tapped = pad.tapped()                  # read every pass, so touches before the end are dropped
    if tapped and finished:                # restart only once the tick stays on
        if time.ticks_diff(now, first_tap) > RESTART_WINDOW_MS:
            taps = 0                       # too slow: count from this touch again
        if taps == 0:
            first_tap = now
        taps += 1
        if taps == RESTART_TAPS:           # start a new 25 minutes
            start = now
            finished = False
            taps = 0

    if not finished:
        elapsed = time.ticks_diff(now, start)
        if elapsed < TOTAL_MS:
            ws2812.show(countdown_frame(elapsed))
        elif elapsed < FLASH_END_MS:
            flash_on = (elapsed - TOTAL_MS) // FLASH_MS % 2 == 0
            ws2812.show(tick if flash_on else ws2812.BLANK)
        else:
            ws2812.show(tick)              # stays on the tick until a restart
            finished = True

    time.sleep_ms(touch.POLL_MS)
