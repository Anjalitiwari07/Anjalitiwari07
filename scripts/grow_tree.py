"""Grow a small pixel tree based on GitHub contributions.

Stages are intentionally slow. The tree should feel earned, not decorated.
"""
import json
import os
import urllib.request

USER = "Anjalitiwari07"

# pixel maps, . empty, T trunk, L leaf, D dark leaf, A apple, G grass
STAGES = [
    # sapling
    [
        "....L....",
        "...LLL...",
        "....T....",
        "....T....",
        "..GGGGG..",
    ],
    # small
    [
        "...LLL...",
        "..LLLLL..",
        ".LLDLLDL.",
        "...TTT...",
        "....T....",
        "....T....",
        "..GGGGG..",
    ],
    # medium
    [
        "..LLLLL..",
        ".LLLLLLL.",
        "LLDLLLDLL",
        "LLLLLLLLL",
        "...TTT...",
        "....T....",
        "....T....",
        ".GGGGGGG.",
    ],
    # full
    [
        ".LLLLLLL.",
        "LLLLLLLLL",
        "LLDLLLDLL",
        "LLLLALLLL",
        ".LLLLLLL.",
        "...TTT...",
        "...TTT...",
        "....T....",
        ".GGGGGGG.",
    ],
    # big, apples
    [
        ".LLLLLLL.",
        "LLALLALLL",
        "LLDLLLDLL",
        "LLLLALLLL",
        "LALLLLLAL",
        ".LLLLLLL.",
        "...TTT...",
        "...TTT...",
        "....T....",
        ".GGGGGGG.",
    ],
]

COLOURS = {
    "T": "#7a4a21",
    "L": "#3f9e2c",
    "D": "#2c7a1e",
    "A": "#e23b3b",
    "G": "#58b368",
}


def contribution_count():
    token = os.environ.get("GITHUB_TOKEN", "")
    if not token:
        return 0
    query = """
    query($login:String!) {
      user(login:$login) {
        contributionsCollection {
          contributionCalendar { totalContributions }
        }
      }
    }
    """
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.load(resp)
        return int(data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"])
    except Exception:
        return 0


def stage_for(count):
    if count >= 150:
        return 4
    if count >= 75:
        return 3
    if count >= 30:
        return 2
    if count >= 10:
        return 1
    return 0


def render(stage):
    rows = STAGES[stage]
    px = 12
    width = max(len(r) for r in rows) * px
    height = len(rows) * px
    rects = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in COLOURS:
                rects.append(f'<rect x="{x*px}" y="{y*px}" width="{px}" height="{px}" fill="{COLOURS[ch]}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" shape-rendering="crispEdges">' + "".join(rects) + "</svg>\n"


if __name__ == "__main__":
    count = contribution_count()
    stage = stage_for(count)
    with open("tree.svg", "w", encoding="utf-8") as f:
        f.write(render(stage))
    print(f"contributions={count} stage={stage}")
