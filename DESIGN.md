# Design Notes

- **Verdict Banner (Colab / Jupyter):** Monospace HTML display with `20px` container font, `24px` verdict text (`#ff6b6b` for Spam, `#4ade80` for Safe), and amber/green probability readouts.
- **CLI / ANSI Palette:**
  - `RED` (`\033[38;5;203m`) — Spam verdict
  - `AMBER` (`\033[38;5;214m`) — Spam drivers & borderline margins
  - `GREEN` (`\033[38;5;82m`) — Safe verdict & safe drivers
  - `CYAN` (`\033[38;5;117m`) — Labels & section headers
- **Spacing:** Single blank line after printed lines via `print_spaced()`.
