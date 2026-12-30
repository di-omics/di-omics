"""Make the learning curve on the profile README: the scaling run of retest-or-explore.

    python3 assets/make_curve.py

Writes 3 files next to this script:

    scaling-rl-light.svg, scaling-rl-dark.svg   for wide pages
    scaling-rl-narrow.svg                       for phones (follows the phone's theme)

Every number is copied from https://github.com/di-omics/retest-or-explore at commit e38721f:
the table under "Scaling RL" in README.md, and the per-seed columns of
scaling/out/results/RESULTS.md (summary.json, rl_per_seed). The score is the share of squared
prediction error that screening removes after 384 wells, on 80 test cell lines. The readings are
a replay of a public drug screen: no new experiment ran.
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent

# training episodes, mean of the 4 seeds, the 4 seeds
RL = [
    (0, 0.281, [0.285, 0.295, 0.267, 0.278]),
    (64, 0.257, [0.287, 0.294, 0.245, 0.203]),
    (256, 0.271, [0.271, 0.303, 0.259, 0.253]),
    (1024, 0.291, [0.281, 0.284, 0.294, 0.303]),
    (4096, 0.299, [0.301, 0.299, 0.292, 0.304]),
    (16384, 0.305, [0.304, 0.301, 0.309, 0.306]),
]
# scripted planners on the same campaigns: score, short name
RULES = [
    (0.313, "A coding agent's rule"),
    (0.293, "Fixed repeat rule"),
    (0.282, "Never retest"),
]
TICKS = ["untrained", "64", "256", "1,024", "4,096", "16,384"]

LIGHT = {"line": "#d1d9e0", "ink": "#1f2328", "soft": "#59636e", "accent": "#2a78d6", "seed": "#6aa0e2"}
DARK = {"line": "#3d444d", "ink": "#f0f6fc", "soft": "#9198a1", "accent": "#6cb0ff", "seed": "#5080b9"}
FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"


def css(c):
    return (f".grid{{stroke:{c['line']}}}.ink{{fill:{c['ink']}}}.soft{{fill:{c['soft']}}}"
            f".accent{{fill:{c['accent']}}}.seed{{fill:{c['seed']}}}.rl{{stroke:{c['accent']};fill:none}}"
            f".rule{{stroke:{c['soft']};fill:none}}.top{{stroke:{c['ink']};fill:none}}")


def svg(width, height, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}" font-weight="300"><style>{style}</style>{body}</svg>\n')


def chart(x0, x1, y0, y1, size, dot, key=None, ticks=TICKS):
    """The plot between x0..x1 and y0..y1. size: label font size. key: how far to the right of
    the 4 end values their names start; None leaves only the values there."""
    lo, hi = 0.195, 0.325

    def py(v):
        return round(y1 - (v - lo) * (y1 - y0) / (hi - lo), 1)

    step = (x1 - x0) / (len(RL) - 1)
    xs = [round(x0 + i * step, 1) for i in range(len(RL))]
    left, right = x0 - 0.45 * step, x1 + 0.3 * step
    b = ""
    for v in (0.20, 0.25, 0.30):
        b += (f'<line class="grid" x1="{left}" y1="{py(v)}" x2="{right}" y2="{py(v)}"/>'
              f'<text class="soft" x="{left - 10}" y="{py(v) + size * 0.34:.1f}" font-size="{size}" '
              f'text-anchor="end">{v:.2f}</text>')
    for i, (score, _) in enumerate(RULES):
        cls, extra = ("top", ' stroke-width="1.6"') if i == 0 else ("rule", ' stroke-dasharray="5 5"')
        b += f'<line class="{cls}" x1="{left}" y1="{py(score)}" x2="{right}" y2="{py(score)}"{extra}/>'
    # the mean line first, then the seed dots on top of it, then the mean markers
    pts = " ".join(f"{x},{py(mean)}" for x, (_, mean, _) in zip(xs, RL))
    b += f'<polyline class="rl" points="{pts}" stroke-width="{dot * 0.8:.1f}" stroke-linejoin="round"/>'
    for x, (_, _, seeds) in zip(xs, RL):
        for k, v in enumerate(seeds):
            b += (f'<circle class="seed" cx="{x + (-4.4, -2.7, 2.7, 4.4)[k] * dot:.1f}" cy="{py(v)}" '
                  f'r="{dot}"/>')
    for x, (_, mean, _) in zip(xs, RL):
        b += f'<circle class="accent" cx="{x}" cy="{py(mean)}" r="{dot * 1.6:.1f}"/>'
    for x, tick in zip(xs, ticks):
        b += (f'<text class="soft" x="{x}" y="{y1 + size * 1.7:.1f}" font-size="{size}" '
              f'text-anchor="middle">{tick}</text>')
    # the 4 end values, spread so that the labels do not touch
    ends = [(RULES[0][0], RULES[0][1], "ink", 400), (RL[-1][1], "RL, 16,384 episodes", "accent", 500),
            (RULES[1][0], RULES[1][1], "soft", 400), (RULES[2][0], RULES[2][1], "soft", 400)]
    ys, gap = [], size * 1.22
    for v, *_ in ends:
        y = py(v) + size * 0.34
        ys.append(max(y, ys[-1] + gap) if ys else y)
    shift = min(0, (py(ends[0][0]) + size * 0.34 - gap * 0.35) - ys[0])
    for (v, name, cls, weight), y in zip(ends, ys):
        y = round(y + shift - (gap * 0.35 if v == ends[0][0] else 0), 1)
        b += (f'<text class="{cls}" x="{right + 12}" y="{y}" font-size="{size}" '
              f'font-weight="{weight}">{v:.3f}</text>')
        if key is not None:
            b += (f'<text class="{cls}" x="{right + 12 + key}" y="{y}" font-size="{size}" '
                  f'font-weight="{weight}">{name}</text>')
    return b, xs, py, right


def wide(colors):
    width, height = 1240, 500
    b, xs, py, right = chart(150, 880, 86, 404, 22, 4.2, key=78)
    b += ('<text class="ink" x="0" y="24" font-size="22" font-weight="400">Score after 384 wells of a replayed '
          'public drug screen. Higher is better.</text>'
          '<text class="soft" x="0" y="54" font-size="20">The share of squared prediction error that screening removes, '
          'on 80 test cell lines. No new experiment ran.</text>'
          f'<text class="soft" x="{(xs[0] + xs[-1]) / 2}" y="486" font-size="22" '
          'text-anchor="middle">training episodes (from 64 on, 4x more at each step)</text>'
          f'<text class="soft" x="{xs[2] + 34}" y="{py(0.2235)}" font-size="19">64 and 256 episodes: below the '
          'untrained start, within the noise</text>'
          f'<text class="soft" x="{right + 12}" y="{py(0.2485)}" font-size="19">Dots: the 4 seeds.</text>'
          f'<text class="soft" x="{right + 12}" y="{py(0.2485) + 26}" font-size="19">Line: their mean.</text>')
    return svg(width, height, css(colors), b)


def narrow():
    width = 700
    b, xs, py, right = chart(104, 566, 130, 474, 23, 5, ticks=["0"] + TICKS[1:])
    b += ('<text class="ink" x="0" y="26" font-size="25" font-weight="400">Score after 384 wells (higher is better)</text>'
          '<text class="soft" x="0" y="60" font-size="24">Replay of a public drug screen: no new experiment ran.</text>'
          '<text class="soft" x="0" y="92" font-size="24">Share of squared prediction error removed, 80 test cell lines.</text>'
          f'<text class="soft" x="{(xs[0] + xs[-1]) / 2}" y="552" font-size="22" '
          'text-anchor="middle">training episodes (from 64 on, 4x more per step)</text>'
          f'<text class="soft" x="{(xs[0] + xs[-1]) / 2}" y="582" font-size="22" '
          'text-anchor="middle">(dots: 4 seeds; line: their mean)</text>')
    rows = [(RULES[0][0], RULES[0][1], "ink", 400), (RL[-1][1], "RL, 16,384 episodes", "accent", 500),
            (RULES[1][0], RULES[1][1], "soft", 400), (RULES[2][0], RULES[2][1], "soft", 400)]
    for i, (v, name, cls, weight) in enumerate(rows):
        x, y = (i % 2) * 356, 638 + (i // 2) * 42
        b += (f'<text class="{cls}" x="{x}" y="{y}" font-size="25" font-weight="{weight}">'
              f'{v:.3f}  {name}</text>')
    style = css(LIGHT) + "@media (prefers-color-scheme:dark){" + css(DARK) + "}"
    return svg(width, 694, style, b)


if __name__ == "__main__":
    for episodes, mean, seeds in RL:
        assert abs(sum(seeds) / 4 - mean) < 0.0011, (episodes, mean, seeds)   # rounded seeds agree with the mean
    files = {"scaling-rl-light.svg": wide(LIGHT), "scaling-rl-dark.svg": wide(DARK),
             "scaling-rl-narrow.svg": narrow()}
    for name, text in files.items():
        assert text.isascii()
        (OUT / name).write_text(text)
    print("wrote", ", ".join(files))
