import os
import sys

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
try:
    with open(path, "r", encoding="utf-8") as entry_file:
        line = entry_file.read().rstrip("\n")
except OSError as error:
    print(error, file=sys.stderr)
    sys.exit(1)

if len(line) > 160:  # bounty cap
    print("entry.txt exceeds 160 characters", file=sys.stderr)
    sys.exit(1)

print(line, end="\n")
sys.exit(0)
