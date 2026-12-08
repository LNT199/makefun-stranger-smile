"""A wobbly first-timer goes down on the ice, and instead of staring,
three onlookers turn the fall into a performance — then get thanked
with medals that exist only in her imagination."""

import os

ENTRY = "After a beginner tumbles at the rink, three strangers call it \u201ca spin,\u201d \u201ca bow,\u201d and \u201ca floor inspection,\u201d help her up, and receive her imaginary medals."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
