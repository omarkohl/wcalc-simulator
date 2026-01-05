# wcalc-simulator

Simulates dice rolls to test [Wager Calculator](https://w.ratfr.de/) wager outcomes.

## Scripts

- `roll_dice.py` - Rolls an 8-sided die 1000 times using cryptographically secure randomness, saves results to `rolls.json`
- `analyze_rolls.py` - Reads rolls, generates `results.md` with Wager Calculator links and payment summary

## Usage

```bash
uv run python roll_dice.py
uv run python analyze_rolls.py
```
