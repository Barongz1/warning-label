import os
import sys


def main():
    line = "WARNING: Runs on caffeine and spite. Will claim to be 'five minutes away' while still in bed. Do not operate before coffee."
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants UTF-8 text of 1 to 180 characters, not only whitespace,
    # and the task caps the line at 25 words.
    if not line.strip():
        sys.exit("entry is blank")
    if len(line) > 180:
        sys.exit("entry is %d characters, over the 180 limit" % len(line))
    if len(line.split()) > 25:
        sys.exit("entry is %d words, over the 25-word limit" % len(line.split()))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
