# Mahjong Solitaire

A logic puzzle game in the style of Mahjong Solitaire, written in Python — match pairs of identical tiles, remove them from the board, and win when they are all gone.

---

## How the application works

- **Main menu** — On launch, the screen shows the title "Mahjong" and buttons: **Level 1**, **Level 2**, **Level 3**, and **Quit**. Choosing a level starts the game with the corresponding tile layout. Level 3 is intentionally unbeatable and is for demonstration only, to show the lose (game over) state.
- **Gameplay** — Tiles are arranged on the board in layers (3D-style). Click two **free** tiles of the same type (same colour/symbol) to remove them. A tile is free when it is not covered by another tile and has at least one free side (left or right).
- **Goal** — Remove all tiles (win) or reach a state where no valid move is possible (lose).
- **Points and time** — You get 100 points per match; the current score and game time are shown on screen.
- **Sound** — Separate music for the menu and for the game, plus sounds for matching, winning, and losing.
- **Animations** — A subtle bounce when selecting a tile and a vanish animation when removing a pair.
- **Score saving** — After winning, you can enter your name and save the result (points, time, level) to `scores.txt`.

---

## Technologies and tools used

- **Python 3** — Programming language of the application.
- **Pygame** — Library for 2D graphics, window management, mouse and keyboard input, sound (music and effects), and animation.
- **Python standard library** — `math` (animations), `os` (paths to sound files), `sys` (application exit), `collections.Counter` (tile distribution validation).
- **External files** — Background image (`image/background.jpg`), sound files in `sounds/` (menu, game, match, win, lose), score output in `scores.txt`.

### Project structure

- `main.py` — Entry point: menu loop → level selection → start game.
- `menu.py` — Menu screen, level buttons, integration with `SoundManager`.
- `gameboard.py` — Game logic (board, events, win/lose), drawing, animations, score saving, `SoundManager`.
- `tile.py` — Tile definition (position, type, drawing, matching, layout validation).
- `tileset.py` — Tile set: initialization from layout, “free” tile check, click detection.
- `layout.py` — Tile layout data (x, y, z coordinates and type) for each level.
- `levels.py` — Level classes (Level1, Level2, Level3) returning the appropriate layout.

---

## Running the application

1. Install Python 3 and Pygame:
   ```bash
   pip install pygame
   ```
2. From the project directory, run:
   ```bash
   python main.py
   ```
3. Ensure the project folder contains the `image/` and `sounds/` directories with the background and sound files (as described above).

---

## CV summary (one sentence)

**Desktop application — Mahjong Solitaire logic game in Python using Pygame: menu, three levels, points and timer, sound, animations, and score saving to file.**
