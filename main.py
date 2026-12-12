#!/usr/bin/env python3
"""Honest restart popup, assembled from its three beats."""

POPUP_HEADLINE = "Restart Required to Install Updates"
WORST_MOMENT = "— right now, with 40 unsaved tabs, a 3-hour download at 97%, and a meeting in 4 minutes."
GOODBYE = "Sure. Let me just say goodbye to everything first."

def popup_line():
    return " ".join([POPUP_HEADLINE, WORST_MOMENT, GOODBYE])


if __name__ == "__main__":
    print(popup_line())
