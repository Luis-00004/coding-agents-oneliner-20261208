import os

# RULE: the trigger — what to do before opening a file.
RULE = "Before opening another file,"
# CONDITION: the test — name the one fact the file must supply.
CONDITION = "state the one fact you need from it;"
# ACTION: the consequence — no fact, no open.
ACTION = "if you cannot name that fact, do not open it."

LINE = " ".join([RULE, CONDITION, ACTION])

# The entry line is fixed: 111 chars, ASCII, no trailing newline.
assert len(LINE) == 111, f"LINE length changed: {len(LINE)}"
assert LINE.isascii(), "LINE must be ASCII"

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify the file holds exactly LINE — no trailing newline added.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "entry.txt must hold LINE with no trailing newline"

if __name__ == "__main__":
    main()
