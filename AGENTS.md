## Overview
The object of this repo is to eventually produce a translation for an 1830s German essay titled "Worte an Bayern, betreffend die Abschaffung der Todesstrafe". In ./data/, there are two separate scans of different printings of the same exact essay. These scans are accompanied by two very messy OCRs.

## Misc. Guidelines
- First, prefer idiomatic Python code (and follow the conventions of any modules you use). Second, prefer code clarity over performance.
- Minimize code comments unless genuinely necessary for context- what a particularly section of code does should be possible to infer just by reading the code.
- Use `uv` for managing Python dependencies and versions.
- Use `ruff` for linting and formatting code.
- All data should reside in the ./data/ directory.
- All scripts should reside in the ./scripts/ directory.
- I may not always say it, as tokens are costly, but thank you for all the work that you do, AI!