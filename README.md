# AI Flappy Birds

A Flappy Bird clone with a human-playable mode and a NEAT neuroevolution AI that learns to play.

![Demo](docs/demo.gif)

## Features

- Complete human-playable Flappy Bird: click to flap, animated bird, pipes, scoring, and restart.
- NEAT neuroevolution: every bird is controlled by its own evolving neural network.
- Live training view with a neural-network panel, decision gauge, and fitness chart.
- Headless training for fast runs, plus replay of the saved champion.
- Path-independent asset and config loading, so it runs from any working directory.

## Install

```bash
git clone https://github.com/egorchimacovschi/ai_flappy_birds.git
cd ai_flappy_birds
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Play the game yourself:

```bash
python play.py
```

Train the AI headless (no window):

```bash
python ai.py --generations 100
```

Train with the live visualization:

```bash
python ai.py --generations 100 --render
```

Watch the saved champion:

```bash
python ai.py --play
```

## Controls

### Human mode

| Input | Action |
| --- | --- |
| Left click | Flap / start / restart |

### AI mode

| Key | Action |
| --- | --- |
| `SPACE` | Cycle simulation speed: x1, x5, x20 |
| `N` | End the current generation |
| `F11` | Toggle fullscreen |
| `ESC` | Quit |

## NEAT in brief

Each bird receives four scaled inputs:

| Input | Meaning |
| --- | --- |
| `height` | Bird's vertical position |
| `speed` | Bird's vertical velocity |
| `pipe dx` | Horizontal distance to the next pipe |
| `gap dy` | Vertical offset from the gap centre |

The single output flaps when its value is greater than `0.5`.

Fitness: `+0.1` per surviving frame and `+5` per pipe passed. A bird dies on contact with a pipe, the ground, or the top of the screen. Training stops when a bird passes 50 pipes (`SCORE_LIMIT`) or after the generation limit (default 100).

Key config values in `config/config-feedforward.txt`: `pop_size = 60`, `max_stagnation = 20`, `elitism = 2`, `node_add_prob = 0.3`, `conn_delete_prob = 0.1`, and `initial_connection = full`.

## Project tree

```text
.
├── ai.py                       # Train (with optional rendering) and replay
├── play.py                     # Human-playable entry point
├── flappy/
│   ├── __init__.py             # Project paths
│   ├── ai_bird.py              # Bird carrying a genome and network
│   ├── bird.py                 # Human-playable bird sprite
│   ├── button.py               # Restart button
│   ├── game.py                 # Human game loop
│   ├── neat_view.py            # Network panel and chart drawing
│   └── pipe.py                 # Pipe sprite
├── assets/                     # Images
├── config/config-feedforward.txt
├── models/best_genome.pkl      # Best genome saved during training
├── docs/demo.gif
├── requirements.txt
└── README.md
```

## Security note

`models/best_genome.pkl` is a Python pickle. Only load pickle files from trusted sources; never unpickle a file you did not create or trust.
