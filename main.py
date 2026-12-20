import os

LINE = "Fifth snooze. I've told your 9 a.m. meeting you're 'five minutes away' since 7:40. We both know."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
