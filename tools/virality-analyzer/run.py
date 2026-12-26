#!/usr/bin/env python3
"""Run the analyzer from anywhere, with no install and no manual path step.

`python3 -m virality` only works with the working directory set to this folder, and the first thing
a fresh checkout does is run it from the repository root. On 2026-12-26 a day of films was scored
from a checkout that had never been fetched, and part of what makes that happen is a first run that
fails for a reason that has nothing to do with the film.

    python3 tools/virality-analyzer/run.py analyze film.mp4 --title "..." --lane motivation
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from virality.__main__ import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
