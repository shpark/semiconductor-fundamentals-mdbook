#!/usr/bin/env python3
"""Regenerate all figures of the book. Run: python3 diagrams/build.py

Waveforms need only the standard library. Circuits also need Schemdraw:
pip install -r diagrams/requirements.txt
"""
import sys
from importlib.util import find_spec

sys.dont_write_bytecode = True      # no __pycache__ in the book folder

import figures
import waves_a
import waves_b
import waves_c

waves_a.main()
waves_b.main()
waves_c.main()
print("Waveforms: 19 figures written.")
print(f"Plots, blocks and sketches: {figures.main()} figures drawn.")

if find_spec("schemdraw"):
    import circuits
    circuits.main()
    print("Circuits: 9 figures written.")
else:
    print("Circuits: SKIPPED, because schemdraw is not installed. The 9 existing files were not changed.\n"
          "To regenerate them: pip install -r diagrams/requirements.txt")
