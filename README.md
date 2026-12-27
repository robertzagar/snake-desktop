# Snake Desktop (Python / Tkinter)

A classic dark-arcade Snake game built in Python 3 using `tkinter`, complete with high-score tracking, speed progression, and headless unit tests.

### Features
* **Safe Launch:** Starts paused (`PAUSED — Press Start or P`) with a clickable `Start / Pause` button in the HUD.
* **Responsive Controls:** `Arrow Keys` or `WASD` with 180-degree reversal protection, `P` to pause/resume, `R` to restart.
* **Modular Design:** Pure-Python `SnakeGame` state engine (`snake_game.py`) tested independently via `test_snake.py`.

### Quick Start
```bash
python3 main.py
python3 -m unittest test_snake.py
```

---

## Built with a 100% Local Multi-Agent AI Pipeline

This project was architected, implemented, tested, and verified autonomously using a self-hosted local AI software engineering pipeline running on Debian Linux with **zero cloud APIs**:

* **Orchestration:** `n8n` multi-phase state machine (Meta-Planning -> System Architecture -> Class Design -> Method-by-Method Implementation -> Automated Build/Smoke/Audit Loop -> Final UX & Logic Review).
* **Local Models (`Ollama`):**
  * `qwen3:14b` — System Architect, Class Designer, Function Splitter, and Autonomous Build Fixer.
  * `devstral-small-2:24b` — Function Coder and Final Holistic UX/Logic Reviewer.
  * `qwen2.5-coder:14b` — Module & Class Assembler.
* **Automated Verification:** Deterministic AST/link/timing audits, headless `unittest` suites, and simulated GUI smoke tests.

[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/robertzagar)
