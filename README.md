# RP2040-Matrix Apps

Little apps for a little LED matrix computer

Plug it in and it runs.

This project runs on the [Waveshare RP2040-Matrix](https://www.waveshare.com/rp2040-matrix.htm), a development board built around the [Raspberry Pi RP2040](https://www.raspberrypi.com/products/rp2040/) microcontroller.

## Development Board

| Front | Back |
|:---:|:---:|
| <img src="docs/rp2040-matrix-front.png" width="300"> | <img src="docs/rp2040-matrix-back.png" width="300"> |

| # | Description |
|---|---|
| 1 | USB Type-C connector |
| 2 | 5×5 RGB LED matrix |
| 3 | Touch pads (GP8–GP14) |
| 4 | BOOT button |
| 5 | RESET button |
| 6 | RP2040 dual-core processor |

## Controls

| Control | Description |
|---|---|
| Touch pads (GP8–GP14) | Touch the pads inside the yellow outline to control apps that react to touch. |
| BOOT button | Press to switch to the next app; after the last one it starts over. |
| RESET button | Press to restart the board; it starts again on the same app. |

## Apps

Press BOOT to step through the apps in this order.

| Name | Description | Preview | Demo |
|---|---|---|---|
| avatar | Touch to change the avatar | <img src="preview/avatar.gif" width="100"> | |
| clock | Analog clock | <img src="preview/clock.gif" width="100"> | [▶️](demo/clock.gif) |
| dice | Touch to roll a die | <img src="preview/dice.gif" width="100"> | |
| emoji | Touch to change the emoji | <img src="preview/emoji.gif" width="100"> | |
| flag | Touch to wave a flag | <img src="preview/flag.gif" width="100"> | |
| heart | Beating heart | <img src="preview/heart.gif" width="100"> | [▶️](demo/heart.gif) |
| name | Name tag | <img src="preview/name.gif" width="100"> | [▶️](demo/name.gif) |
| pomodoro | 25-minute focus timer | <img src="preview/pomodoro.gif" width="100"> | |
| rain | Matrix rain | <img src="preview/rain.gif" width="100"> | [▶️](demo/rain.gif) |
| symbol | Touch to show a symbol | <img src="preview/symbol.gif" width="100"> | |
| tree | Xmas tree | <img src="preview/tree.gif" width="100"> | |

## Developers

This repo is built to be used with AI coding agents that support [Agent Skills](https://agentskills.io).

Tested on macOS with these AI coding agents:

- Claude Code
- GitHub Copilot
- OpenAI Codex

You also need a Mac, an RP2040-Matrix board and a USB Type-C data cable or adapter.

```bash
git clone https://github.com/adob71/rp2040-matrix-apps.git && cd rp2040-matrix-apps
```

Open your AI coding agent in the repo and ask for what you want. It picks the matching skill:

| Prompt | Skill |
|---|---|
| Set up my computer for this repo | `rp2040-matrix-setup` |
| Deploy to my board | `rp2040-matrix-deploy` |
| Add an app that shows a traffic light | `rp2040-matrix-add-app` |

No AI coding agent? The skills in `.agents/skills/` are plain step-by-step instructions you can follow by hand.

## License

MIT. See [LICENSE](LICENSE).

Waveshare and Raspberry Pi are trademarks of their respective owners. This is an independent project, not affiliated with or endorsed by either company.

The [RP2040 Datasheet](docs/rp2040-datasheet.pdf) and [Hardware design with RP2040](docs/hardware-design-with-rp2040.pdf) are © Raspberry Pi Ltd, licensed under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/) and included unmodified. The [RP2040-Matrix schematic](docs/rp2040-matrix-schematic.pdf) is published by Waveshare.
