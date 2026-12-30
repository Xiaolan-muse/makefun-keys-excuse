import os

SENTENCE = (
    "In our defense, we only stepped inside to grab the spare batteries "
    "from the junk drawer, and the door — that smug, self-locking show-off — "
    "slammed shut before we could jingle our way back out."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
