"""Write the entry text."""
import os

TEXT = "Thank you to whoever left two drops: we've framed them as a tasting menu, so the rest of us will brew the actual pot you were too generous to finish."
assert 1 <= len(TEXT) <= 180

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
