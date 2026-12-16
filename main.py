import os
TEXT = """1. Ladle out one-third of the soup; freeze it as salty stock for later.
2. Add the same volume of plain water, plus 2 diced potatoes and 2 carrots.
3. Simmer 12 minutes, until the vegetables are tender; taste.
4. Still salty? Repeat with a smaller swap: remove 1 cup, add 1 cup water.
5. Finish with 1 teaspoon lemon juice or vinegar, 1 tablespoon olive oil, and fresh herbs if you have them.
6. Serve over unsalted rice or with plain bread.
Why it works: dilution is the only real fix; new unsalted bulk spreads the same salt through more soup."""
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
# Revision: dilute first, then rebalance acid and fat.
