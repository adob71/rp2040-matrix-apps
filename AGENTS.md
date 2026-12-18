# RP2040-Matrix apps

Little MicroPython apps for the Waveshare RP2040-Matrix, a board with a 5×5 RGB LED matrix, touch pads and a BOOT button that steps through the apps. The board runs the MicroPython version of the `.uf2` file in `firmware/`. The tooling and skills assume macOS.

## Repository map

- `apps/` has one file per app. `launcher.py`, in the repository root, is installed on the board as `main.py` and runs them one at a time.
- `lib/` has the shared code: `ws2812.py` for the LEDs, `touch.py` for the touch pads, `text.py` for drawing text and `font.py` for the glyph data. `font.py` is generated, so never edit it by hand.
- `fonts/` has the 3x5 pixel fonts (blocked, notched, rounded). `tools/make_font.py` converts one of them into `lib/font.py`: set `FONT` in the script, then run `.venv/bin/python tools/make_font.py`.
- `tools/` also has `make_preview.py`, which runs an app on the computer and records its GIF in `preview/`, `make_demo.sh`, which turns a `.mov` into a GIF in `demo/`, and `make_banner.py`, which draws `docs/banner.png`. Run the Python tools with `.venv/bin/python`.
- `preview/` has the app preview GIFs, `demo/` the demo GIFs and `docs/` the board drawings, banner, RP2040 datasheet, Hardware design with RP2040 guide and board schematic (PDF).
- `firmware/` has the MicroPython `.uf2` file. `deploy.sh --firmware` flashes it on a board in BOOTSEL mode, and `deploy.sh --apps` copies the launcher, `lib/` and `apps/` to the board and resets it.

## Skills

Use the skills in `.agents/skills/` for these tasks instead of improvising:

- `rp2040-matrix-setup` installs the tools, checks the USB connection and creates the preview `.venv`. Run it once per computer, and again in each new clone.
- `rp2040-matrix-add-app` adds an app and its preview. The app rules are in `.agents/skills/rp2040-matrix-add-app/references/app-guide.md`.
- `rp2040-matrix-deploy` flashes the firmware on a new board and deploys the apps.

`.claude/skills` is a symlink to `.agents/skills` so Claude Code finds the same skills. Edit the skills in `.agents/skills/`.

## Rules

- Apps import only `time`, `ws2812`, `touch`, `text`, `random` and `math`, and sleep on every pass of their main loop. They never read the BOOT button or use `machine` or `rp2`.
- The `APPS` lists in `launcher.py` and `tools/make_preview.py` and the table in `README.md` stay in alphabetical order.
- Ask before running `./deploy.sh --firmware` or deleting files on the board. Never leave `mpremote repl` open.
- Do not commit unless asked. Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) in American English, with one short, specific line, such as `feat(skills): add rp2040-matrix-deploy skill`.
- After changing the font or a font-dependent tool, regenerate `lib/font.py` and the affected previews.
- The README is for users and is written in American English ("colors"). Keep it short.