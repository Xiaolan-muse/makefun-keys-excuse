import os

SENTENCE = (
    "In our defense, we were on the hook doing our one job — waiting "
    "to be picked up — when you stormed out, locked the door, and "
    "promoted us to indoor hostages."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
