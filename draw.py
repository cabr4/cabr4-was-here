"""Draws on my GitHub contribution graph.

The graph is a grid with one column per week and one row per day, starting on Sunday.
Each character in PICTURE is one day. SHADES says how many commits that day gets:
the more commits, the brighter the green. Blank days are left alone.
"""
import subprocess
from datetime import date, datetime, time, timedelta, timezone

START = date(2025, 12, 28)  # a Sunday: the first column of the graph
SHADES = {" ": 0, ".": 1, ":": 5, "+": 10, "#": 15}
AUTHOR = "Kev A.K.A. cabr4 <45203956+cabr4@users.noreply.github.com>"

PICTURE = [
    ".:......................##.............:##...   .. ..",
    ".......:...... .........##............:###....# ..#.",
    "....:.....:####+.+####:.#####:.##:##.:#+##.. .#####.",
    "...:#: ...##.. ......##.##..##.###+..#+.##...+#...#+",
    "....:. ...##.....:#####.##..##.##:...######.. ## ##:",
    ".:........++.....++..++.++..++.++.......++.. ..+##..",
    ".......:..:+++++.:+++++.+++++:.++.......++... . #..#",
]


def picture_days():
    for row, line in enumerate(PICTURE):
        for column, shade in enumerate(line):
            yield START + timedelta(weeks=column, days=row), SHADES[shade]


def pixel(day, number):
    """One commit in git's fast-import format, dated on the given day."""
    when = int(datetime.combine(day, time(12, number), timezone.utc).timestamp())
    text = f"{day} #{number + 1}\n"
    return (
        "commit refs/heads/main\n"
        f"author {AUTHOR} {when} +0000\n"
        f"committer {AUTHOR} {when} +0000\n"
        "data 5\npixel\n"
        f"M 100644 inline pixel.txt\ndata {len(text)}\n{text}\n"
    )


if __name__ == "__main__":
    commits = [pixel(day, n) for day, total in sorted(picture_days()) for n in range(total)]
    subprocess.run(["git", "fast-import", "--quiet", "--force"], input="".join(commits).encode(), check=True)
    print(f"{len(commits)} commits")
