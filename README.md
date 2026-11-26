# Pixel Chess

A retro pixel-art chess game written in Python with [Pyxel](https://github.com/kitao/pyxel), and the starting point for my own chess-playing AI.

## Project goal

The end goal is to build **my own chess bot that I can play against**. The game is the environment; the bot is the AI/ML part.

1. **Game:** a fully playable chess game with all the rules, built from scratch.
2. **Classic bot:** an opponent that looks a few moves ahead (minimax with alpha-beta pruning) and scores positions with simple rules such as material count.
3. **Learned evaluation:** a small neural network trained on real games and positions (for example from the Lichess open database) to judge how good a position is.
4. **Self-play:** reinforcement learning, where the bot plays against itself and improves from wins and losses.

The bot will play white, so I can play black.

## Current status

- [x] Pixel-art chessboard (8×8, 16×16 pixel squares)
- [x] Hand-drawn sprites for all 12 pieces
- [x] Board stored in memory as an 8×8 list, drawn from that list
- [x] Mouse clicks converted to board squares
- [ ] Select and move pieces with two clicks
- [ ] Movement rules for each piece
- [ ] Captures, check, checkmate, castling, en passant, promotion
- [ ] Turn system (white / black)
- [ ] Classic bot (minimax)
- [ ] Neural network evaluation
- [ ] Self-play training

## How to run

Requires Python 3.

```bash
# create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# install dependencies
pip install -r requirements.txt

# run the game
python chess.py
```

## Controls

| Input       | Action                  |
|-------------|-------------------------|
| Left click  | Select a square         |
| Q or Esc    | Quit                    |

## Project files

| File            | Purpose                                  |
|-----------------|------------------------------------------|
| `chess.py`      | Game code                                |
| `chess.pyxres`  | Pyxel resource file with the piece sprites |

To edit the sprites: `pyxel edit chess.pyxres`

## Built with

- Python
- [Pyxel](https://github.com/kitao/pyxel), a retro game engine for Python
