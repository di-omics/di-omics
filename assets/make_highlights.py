"""Make the highlight tiles shown at the top of the profile README.

Each tile is one area of the profile with one checkable number from a public
repository. Edit the list
below, then run:

    python3 assets/make_highlights.py

It writes a light and a dark SVG per tile next to this file.
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent

# area, number, unit, two short lines, repository. One tile per area of the
# profile, in the order of its sections. Keep every number checkable in the
# repository it names.
TILES = [
    ("Biology", "12", "analysis decisions",
     ["from a paper I co-first-authored,", "as tasks for AI agents"],
     "epigenomics-evals"),
    ("Agentic analysis", "1,041", "of 1,041 verdicts",
     ["reproduced by an independent", "grader of 2 public benchmarks"],
     "sc-zprime"),
    ("Lab automation", "16", "MCP tools",
     ["in 1 server for 4 lab instruments,", "on PyLabRobot, simulation first"],
     "plr-mcp"),
    ("Robotics", "19", "lab-handling tasks",
     ["for 2 robot arms in simulation,", "with recorded model results"],
     "robot-lab-handling"),
]

THEMES = {
    "light": {"line": "#d8dee4", "ink": "#24292f", "soft": "#6b7280",
              "accent": "#5b7089"},
    "dark": {"line": "#30363d", "ink": "#e6edf3", "soft": "#8b949e",
             "accent": "#9fb3c8"},
}

FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"


def tile(area, number, unit, lines, repo, theme):
    c = THEMES[theme]
    text = "".join(
        f'<text x="26" y="{162 + 21 * i}" font-size="15.5"'
        f' fill="{c["soft"]}">{line}</text>'
        for i, line in enumerate(lines))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 230"'
        f' font-family="{FONT}" font-weight="300">'
        '<rect x="0.5" y="0.5" width="299" height="229" rx="6" fill="none"'
        f' stroke="{c["line"]}"/>'
        f'<text x="26" y="34" font-size="14" font-weight="400"'
        f' fill="{c["ink"]}">{area}</text>'
        f'<line x1="26" y1="46" x2="274" y2="46" stroke="{c["line"]}"/>'
        f'<text x="24" y="104" font-size="64" font-weight="200"'
        f' fill="{c["ink"]}">{number}</text>'
        f'<text x="26" y="132" font-size="17" fill="{c["accent"]}">'
        f'{unit}</text>'
        f'{text}'
        f'<text x="26" y="212" font-size="13" font-family="{MONO}"'
        f' font-weight="400" fill="{c["ink"]}">{repo}</text>'
        '</svg>\n')


if __name__ == "__main__":
    for index, (area, number, unit, lines, repo) in enumerate(TILES, start=1):
        for theme in THEMES:
            path = OUT / f"highlight-{index}-{theme}.svg"
            path.write_text(tile(area, number, unit, lines, repo, theme))
    print(f"Wrote {2 * len(TILES)} tiles to {OUT}")
