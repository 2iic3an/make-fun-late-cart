# The Funniest One-Line Late Excuse
# A tiny traffic jam with a proud parent and a nearly-qualified toddler.
# You cannot honk at a driving lesson; you can only respect the process.
import os

ENTRY = "Sorry \u2014 I got stuck behind a man teaching his toddler to parallel-park a shopping cart, and honestly, the kid was close."

def main():
    # One line out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
