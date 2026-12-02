"""One Funny Line: An AI Agent's Week.

Entry for make.fun bounty "One Funny Line: An AI Agent's Week"
(u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f). The entry text is
159 characters: one agent's whole week, Monday to Friday, ending with the
feature shipping the agent. Winner of a 14-candidate blind tournament,
calibrated 2-0 against the previous genre winner.
"""

import os

TEXT = "Monday: shipped a feature. Tuesday: shipped a bug. Wednesday: shipped an apology. Thursday: shipped the feature again, quieter. Friday: the feature shipped me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
