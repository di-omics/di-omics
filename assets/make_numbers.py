"""Make the row of 4 numbers on the profile README: 1 checkable result per area.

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
    ("Lab automation", "286", "of 775 catalog entries",
     ["have a device route on paper,", "not a tested connection"], "autonomous-lab-instruments"),
    ("Robotics", "13 vs 6", "of 20 plates placed",
     ["by 2 AI models on simulated arms,", "1 attempt per layout, p = 0.065"], "robot-lab-handling"),
    ("Biology", "12", "analysis decisions",
     ["from a paper I co-first-authored,", "as AI-drafted tasks, keys unreviewed"], "epigenomics-evals"),
    ("Agentic analysis", "33 of 91", "repeat cases disagreed",
     ["3 published runs each, on the 6", "public example tasks of scBench"], "sc-zprime"),
]

# The phone version has room for 1 short line per number: the limit a reader must not miss.
NARROW_NOTES = {
    "Lab automation": "have a device route on paper only",
    "Robotics": "simulated, 1 try each, p = 0.065",
    "Biology": "AI-drafted, keys not yet reviewed",
    "Agentic analysis": "published runs on 6 scBench tasks",
}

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
    col, gap, row = 330, 40, 246
    body = ""
    for i, (area, number, unit, _, repo) in enumerate(NUMBERS):
        note = NARROW_NOTES[area]
        x, y = (i % 2) * (col + gap), (i // 2) * row
        body += (
            f'<line class="line" x1="{x}" y1="{y + 1}" x2="{x + col}" y2="{y + 1}" stroke-width="2"/>'
            f'<text class="ink" x="{x}" y="{y + 40}" font-size="25" font-weight="400">{area}</text>'
            f'<text class="ink" x="{x - 4}" y="{y + 120}" font-size="84" font-weight="200">{number}</text>'
            f'<text class="accent" x="{x}" y="{y + 156}" font-size="26">{unit}</text>'
            f'<text class="soft" x="{x}" y="{y + 186}" font-size="20">{note}</text>'
            f'<text class="ink" x="{x}" y="{y + 218}" font-size="21" font-family="{MONO}" '
            f'font-weight="400">{repo}</text>')
    style = css(LIGHT) + "@media (prefers-color-scheme:dark){" + css(DARK) + "}"
    return svg(2 * col + gap, 2 * row - 14, style, body)


if __name__ == "__main__":
    files = {"numbers-light.svg": wide(LIGHT), "numbers-dark.svg": wide(DARK), "numbers-narrow.svg": narrow()}
    for name, text in files.items():
        (OUT / name).write_text(text)
    print("wrote", ", ".join(files))
