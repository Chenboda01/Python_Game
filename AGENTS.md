# My-First-Python-Code — AGENTS.md

## What this is

A single-file interactive terminal game ("THE 67 CHALLENGE") written entirely in `app.py` (2534 lines). Zero external dependencies — standard library only (`random`, `time`).

## Run the game

```bash
python app.py
# or
python3 app.py
```

No install step, no virtualenv, no requirements.

## Repository layout

| Path | Role |
|---|---|
| `app.py` | Entire game — entrypoint, game logic, all content |
| `Python-Game/` | Separate nested repo (has its own `.git/`) — unrelated to the main game; do not modify |

## Architecture

- **Single script** with no module split, no classes, no package structure.
- Player state lives in a global `player` dict (`health`, `xp`, `inventory`, `achievements`).
- Each game section is a standalone `def` (no `class` abstraction).
- Game flow is linear: `main()` calls sections in order → `final_gate()` branches into endings.
- No persistence — progress is lost on exit.

## Endings (reachable from `final_gate()`)

Input at the Final Gate:
- `67` twice → `secret_ending()`
- `67` then anything else → `heaven_ending()` → `heaven_game()`
- `41` → `hell_side()` (infinite quiz loop)
- `developer` → `developer_ending()`
- `cookie` (requires 🍪 Golden Cookie in inventory) → `cookie_ending()`

## Key gotchas for an agent

- **No type hints anywhere** — do not add them; the file uses plain Python with dict-based state.
- **No tests, no linter config, no formatter config** — do not introduce tooling the project does not use.
- The nested `Python-Game/.git/` is its own repo. Never commit inside it. Never assume its files relate to the main game.
- Game uses `raise SystemExit` for ending transitions — not `sys.exit()` or return codes.
- `KeyboardInterrupt` and `EOFError` are handled at the top level with custom messages ("Ctrl+C cannot save you here" in Hell, graceful exit in the main game).
- `heaven_game()` is the only section with a journal system and day-loop state.
- Health caps at 5; XP is never persisted; there is no save/load mechanism.
