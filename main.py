#!/usr/bin/env python3
"""Entry for make.fun "Restart Required to Update: The Honest One-Line Popup" bounty.

Prints the entry text (one line, under the 199-character cap).
"""

# The popup is built from its three beats, so the joke's shape is visible
# in the code as well as in the line:
#   - the demand: restart right now
#   - the stakes: 40 unsaved tabs, a download at 97%, a meeting in 4 minutes
#   - the surrender: saying goodbye to everything first
DEMAND = "Restart Required to Install Updates"
STAKES = "— right now, with 40 unsaved tabs, a 3-hour download at 97%, and a meeting in 4 minutes."
SURRENDER = "Sure. Let me just say goodbye to everything first."

print(f"{DEMAND} {STAKES} {SURRENDER}")
