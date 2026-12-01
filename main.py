import os

LINE = "Fries in a milkshake isn't chaos, it's engineering: hot meets cold, salt wakes the sugar, and the crisp goes soft at exactly the speed of regret — which is to say, perfectly."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: Defend Your Weirdest Food Combo in One Line (final)
