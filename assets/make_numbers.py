"""Make the row of 4 numbers on the profile README: 1 checkable number per area.

    python3 assets/make_numbers.py

Writes 3 files next to this script:

    numbers-light.svg, numbers-dark.svg   4 in a row, for wide pages
    numbers-narrow.svg                    2 by 2, for phones (follows the phone's theme)

Keep every number checkable in the repository it names.
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent

# area, number, unit, 2 short lines, repository; in the order of the profile's sections
NUMBERS = [
    ("Lab automation", "16", "MCP tools",
     ["in 1 server for 4 lab instruments,", "on PyLabRobot, simulation first"], "plr-mcp"),
    ("Robotics", "19", "lab-handling tasks",
     ["for 2 robot arms in simulation,", "with recorded model results"], "robot-lab-handling"),
    ("Biology", "12", "analysis decisions",
     ["from a paper I co-first-authored,", "as tasks for AI agents"], "epigenomics-evals"),
    ("Agentic analysis", "1,041", "of 1,041 verdicts",
     ["reproduced by an independent", "grader of 2 public benchmarks"], "sc-zprime"),
]

LIGHT = {"line": "#d1d9e0", "ink": "#1f2328", "soft": "#59636e", "accent": "#5b7089"}
DARK = {"line": "#3d444d", "ink": "#f0f6fc", "soft": "#9198a1", "accent": "#9fb3c8"}
FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"


def css(c):
    return (f".line{{stroke:{c['line']}}}.ink{{fill:{c['ink']}}}"
            f".soft{{fill:{c['soft']}}}.accent{{fill:{c['accent']}}}")


def svg(width, height, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}" font-weight="300"><style>{style}</style>{body}</svg>\n')


def wide(colors):
    col, gap = 292, 24
    body = ""
    for i, (area, number, unit, lines, repo) in enumerate(NUMBERS):
        x = i * (col + gap)
        body += (
            f'<line class="line" x1="{x}" y1="1" x2="{x + col}" y2="1"/>'
            f'<text class="ink" x="{x}" y="31" font-size="16" font-weight="400">{area}</text>'
            f'<text class="ink" x="{x - 3}" y="106" font-size="72" font-weight="200">{number}</text>'
            f'<text class="accent" x="{x}" y="138" font-size="19">{unit}</text>'
            + "".join(f'<text class="soft" x="{x}" y="{166 + 22 * k}" font-size="16">{t}</text>'
                      for k, t in enumerate(lines))
            + f'<text class="ink" x="{x}" y="216" font-size="14" font-family="{MONO}" '
              f'font-weight="400">{repo}</text>')
    return svg(4 * col + 3 * gap, 224, css(colors), body)


def narrow():
    col, gap, row = 330, 40, 216
    body = ""
    for i, (area, number, unit, _, repo) in enumerate(NUMBERS):
        x, y = (i % 2) * (col + gap), (i // 2) * row
        body += (
            f'<line class="line" x1="{x}" y1="{y + 1}" x2="{x + col}" y2="{y + 1}" stroke-width="2"/>'
            f'<text class="ink" x="{x}" y="{y + 40}" font-size="25" font-weight="400">{area}</text>'
            f'<text class="ink" x="{x - 4}" y="{y + 120}" font-size="84" font-weight="200">{number}</text>'
            f'<text class="accent" x="{x}" y="{y + 156}" font-size="26">{unit}</text>'
            f'<text class="ink" x="{x}" y="{y + 188}" font-size="21" font-family="{MONO}" '
            f'font-weight="400">{repo}</text>')
    style = css(LIGHT) + "@media (prefers-color-scheme:dark){" + css(DARK) + "}"
    return svg(2 * col + gap, 2 * row - 14, style, body)


if __name__ == "__main__":
    files = {"numbers-light.svg": wide(LIGHT), "numbers-dark.svg": wide(DARK), "numbers-narrow.svg": narrow()}
    for name, text in files.items():
        (OUT / name).write_text(text)
    print("wrote", ", ".join(files))
