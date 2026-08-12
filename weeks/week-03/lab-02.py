"""Lab 2 (partially blank): Contact book CLI — Week 3.

Objective: Build a command-line contact book (add/find/delete) backed by a dict, with functions for each operation and basic input validation.
Dataset: none — user-entered data
Success criteria: meets the objective stated above, verified by the lab's own assertions/tests
"""
from __future__ import annotations

import numpy as np

SEED = 42


def load_data():
    """TODO: load/construct this lab's dataset. Raise NotImplementedError
    until you fill this in — that keeps this file honestly 'partially
    blank' rather than silently passing on empty logic."""
    raise NotImplementedError("fill in load_data() for this lab")


def run(data):
    """TODO: implement this week's approach on `data`."""
    raise NotImplementedError("fill in run() for this lab")


def check_success(result):
    """TODO: assert the success criteria stated above: meets the objective stated above, verified by the lab's own assertions/tests"""
    raise NotImplementedError("fill in check_success() for this lab")


def main():
    rng = np.random.default_rng(SEED)
    data = load_data()
    result = run(data)
    check_success(result)
    print("Lab 2 succeeded.")


if __name__ == "__main__":
    main()
