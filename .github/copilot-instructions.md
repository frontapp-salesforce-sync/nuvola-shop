# Instructions for Copilot

This repository is a fictional demo: the promo code service of Nuvola, an online-shop platform for retailers.

- A promo code works from its first day to its last day, both included, in the shop's local date.
- Every bug fix comes with a regression test in `test_promotions.py` that fails before the fix.
- Run `pytest -q` before opening a pull request.
- In the pull request description, explain the cause in one short paragraph and link the issue with "Fixes #<number>".
- Keep changes small: don't reformat code you don't need to change.
