import time
import random
import ws2812
import touch
import text

COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]   # (R, G, B) red, green and blue
SCORE_COLOR = (160, 160, 160)                      # soft white digits

CREDITS = 9                  # credits at the start of a game; a spin costs 1, a win gives 1 back
WIN_CHANCE = 0.10            # chance that a spin wins (0.0 - 1.0)
START_MS = 40                # time per step when a spin starts (fast)
END_MS = 300                 # time per step when the last reel stops (slow)
SPIN_STEPS = 18              # steps before the first reel stops
STOP_GAP = 6                 # extra steps before each next reel stops
RESULT_MS = 1500             # how long the stopped reels stay before the score
FLASH_MS = 200               # on and off time of the winning row
FLASHES = 3                  # how many times the winning row flashes

REELS = (1, 2, 3)            # the reel columns
ROWS = (1, 2, 3)             # the rows each reel shows, top to bottom
PAY_ROW = 2                  # the middle row: 3 of a color here wins

# Built once, so the loop only looks them up.
colors = [ws2812.pack(*c) for c in COLORS]
digits = [text.build_frame(str(n), SCORE_COLOR, level=ws2812.BRIGHTNESS) for n in range(10)]
total_steps = SPIN_STEPS + STOP_GAP * (len(REELS) - 1)
pay_index = ROWS.index(PAY_ROW)                   # where the pay row is in each reel

# Each reel: the color number (0-2) shown in each of its rows, top to bottom.
reels = [[random.randrange(len(COLORS)) for row in ROWS] for column in REELS]


def draw(pay_row_on=True):
    frame = [ws2812.OFF] * 25
    for reel, column in zip(reels, REELS):
        for color, row in zip(reel, ROWS):
            if row != PAY_ROW or pay_row_on:
                frame[row * 5 + column] = colors[color]
    ws2812.show(frame)


def choose_pay_line():
    # Decide the result before the spin, like a real slot machine; the reels only show it.
    if random.random() < WIN_CHANCE:
        return [random.randrange(len(COLORS))] * len(REELS)       # 3 of one color
    while True:
        line = [random.randrange(len(COLORS)) for reel in REELS]
        if line.count(line[0]) != len(line):                    # anything but 3 of a kind
            return line


credits = CREDITS
ws2812.show(digits[credits])                      # show the score before the touch calibration
pad = touch.Touch()                               # learns untouched levels: keep fingers off

state = "score"                                   # "score", "spinning" or "result"
step = 0
won = False
pay_line = []                                     # the colors the pay row will stop on
phase = 0                                         # which flash phase is shown
last = time.ticks_ms()

while True:
    tapped = pad.tapped()                         # read every pass, so touches during a spin are dropped
    now = time.ticks_ms()

    if state == "score":
        if tapped and credits == 0:               # game over: a touch starts a new game
            credits = CREDITS
            ws2812.show(digits[credits])
        elif tapped:
            credits -= 1                          # a spin costs 1 credit
            pay_line = choose_pay_line()
            state = "spinning"
            step = 0
            last = now

    elif state == "spinning":
        wait = START_MS + (END_MS - START_MS) * step // total_steps   # fast to slow
        if time.ticks_diff(now, last) >= wait:
            last = now
            for i, reel in enumerate(reels):
                stop = SPIN_STEPS + STOP_GAP * i                     # the step this reel stops at
                if step < stop:                                      # this reel still turns
                    if step == stop - 1 - pay_index:
                        color = pay_line[i]           # lands on the pay row when the reel stops
                    else:
                        color = random.randrange(len(COLORS))
                    reel.insert(0, color)                            # a new color comes in at the top
                    reel.pop()                                       # and the bottom one rolls away
            step += 1
            draw()
            if step == total_steps:
                won = pay_line.count(pay_line[0]) == len(pay_line)   # 3 of the same color
                if won:
                    credits += 1                  # a win gives 1 credit
                state = "result"
                phase = 0

    elif state == "result":
        elapsed = time.ticks_diff(now, last)
        if elapsed >= RESULT_MS:
            state = "score"
            ws2812.show(digits[credits])
        elif won and elapsed // FLASH_MS > phase and phase < FLASHES * 2:
            phase += 1
            draw(pay_row_on=phase % 2 == 0)       # off, on, off, on, off, on

    time.sleep_ms(touch.POLL_MS)
