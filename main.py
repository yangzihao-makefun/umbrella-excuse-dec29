# The umbrella's own excuse: shameless, specific, almost
# reasonable. A hundred drizzles of service, then one sideways
# gust by the bus stop framed as a personal attack.
# Draft note: "chose dignity over your meeting" gives the
# umbrella a motive, which is what makes the excuse land.

import os

line = (
    "I survived a hundred drizzles for you, but that sideways "
    "gust by the bus stop was not weather, it was a personal "
    "attack, and I chose dignity over your meeting."
)

assert len(line) <= 200
assert line.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)

# Revision: the bus stop detail stayed; a storm alone was
# too generic to sound like this umbrella.
