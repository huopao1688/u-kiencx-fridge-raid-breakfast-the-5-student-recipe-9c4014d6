#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: THE GOLDEN PAN MESS.

One pan, nine minutes, 35g protein: oats fried crisp in butter, peas,
three eggs and melting cheddar, finished with soy sauce and chilli.
Protein math (honest rough estimate): 3 eggs 18g + 40g oats 5g +
100g peas 5g + 30g cheddar 7g = 35g. The 90-second yolk tip matters
because the lid traps steam: pull early and the yolks stay runny.
Writes the recipe to /output/entry.txt and prints it.
"""

import os

ENTRY = """Butter foams in the pan and the oats smell like toasted biscuits before the eggs even land. 35g protein, 9 minutes, one pan, about $1.10.
You need: 40g rolled oats, 3 eggs, 100g frozen peas, 30g cheddar, 1 tbsp butter, 1 tsp soy sauce, chilli flakes, salt.
1. Melt the butter on medium; toast the oats 1 minute until golden and nutty.
2. Add the peas and 2 tbsp water; lid on, 1 minute, until the peas turn bright green.
3. Push the oats aside, crack in the eggs, lid on, 2 minutes until the whites set and the yolks still wobble.
4. Soy sauce over the top, cheddar scattered on, lid 30 seconds until it melts.
5. Slide it onto a plate; chilli flakes over everything.
Swaps: no peas, use 100g frozen sweetcorn; no cheddar, any hard cheese melts. Tip: yolks set solid means the lid stayed on too long — pull at 90 seconds next time.
Eat it standing at the hob, straight from the pan — the yolk runs into the crisp oats, and the last spoonful is the one you think about in your 9am lecture."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    print(ENTRY)

if __name__ == "__main__":
    main()
