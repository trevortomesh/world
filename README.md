# World: A Minimal Grid Agent Simulation

World is a tiny terminal-based simulation where simple agents wander on a 2D grid and trigger interaction rules when they collide. It’s designed as a lightweight sandbox for experimenting with agent behavior, movement, and rule-based interactions.

## What It Does
- Renders a `width x height` grid in the terminal once per second.
- Spawns named agents at configured coordinates, each rendered by a single-character symbol.
- Moves each agent one step per tick (currently random 4-neighborhood movement within bounds).
- Detects when two or more agents occupy the same cell and logs the matching interaction rule.

## Project Structure
- `main.py`: Entry point. Loads `rules.json`, sets up the world, runs the render/update loop, and clears the terminal each tick.
- `world.py`: Defines `World` with agent storage, stepping, and simple interaction resolution (logs triggered rules).
- `agent.py`: Defines `Agent` with a basic `move` method (random step within bounds).
- `rules.json`: Configuration for map size, initial agents, interaction rules, and a placeholder movement strategy.

## Quick Start
Requirements: Python 3.8+ (no external libraries).

Run the simulation:
```bash
python3 main.py
```
Stop with `Ctrl+C`.

## Configuration (`rules.json`)
```json
{
  "map": { "width": 10, "height": 10 },
  "agents": [
    { "name": "A", "symbol": "A", "x": 5, "y": 5 },
    { "name": "B", "symbol": "B", "x": 5, "y": 6 }
  ],
  "interactions": {
    "A meets B": "A becomes B",
    "B meets A": "B becomes A",
    "A meets A": "Both pause for 1 turn"
  },
  "movement": { "strategy": "random" }
}
```
- `map`: Grid dimensions.
- `agents`: Initial agent definitions. `symbol` is what you’ll see printed on the grid.
- `interactions`: Maps a textual key like `"A meets B"` to a description. Currently the engine logs when a rule triggers; it does not yet enforce consequences.
- `movement.strategy`: Placeholder for future strategies; current implementation is always random.

## How It Works
- Each tick:
  1. Render grid with `.` for empty cells and each agent’s `symbol` at its `(x, y)`.
  2. Move every agent one step (randomly chosen from up/down/left/right, clamped to bounds).
  3. Aggregate agents by cell; for any cell with 2+ agents, build a rule key like `"A meets B"` from the first two agents present and, if found in `interactions`, print: `Rule triggered: <key> -> <rule>`.
  4. Sleep 1 second and clear the terminal.

## Notes & Limitations
- Interactions: Logged only; they don’t change agent state yet.
- Multiparty collisions: Only the first two agents in a cell are considered.
- Movement: Always random; the `movement.strategy` field isn’t wired into behavior yet.
- Obstacles/Terrain: Not modeled; the grid is empty space.

## Ideas to Extend
- Implement interaction effects (e.g., transform symbols, remove/merge agents, apply cooldowns).
- Support multiple movement strategies (e.g., seek/avoid, scripted paths) using `rules.json`.
- Deterministic runs via a seed for reproducible simulations.
- Obstacles or resources on the map; pathfinding.
- Step mode and adjustable tick rate; pause/resume.

## Example Output
A tiny 5×5 with two agents might look like:
```
. . . . .
. . A . .
. . . . .
. . . B .
. . . . .
```
And on a collision you’ll see a log, e.g.:
```
Rule triggered: A meets B -> A becomes B
```
