#!/usr/bin/env python3
"""Draw the two animated pictures of the README, each as dark, light and phone files.

Rebuild after a change to the commit-message recipe or to the installer's wording:

    python scripts/build_pictures.py

The recipe text, the descriptions and the commit message are read from the repo, so
they stay true to it. The terminal lines are what `npx skills add` 1.13.1 printed in a
real run (2026-12-31), without the lines that do not matter here.

Every picture opens on its finished state, clears it, and builds it again on one clock.
"""

from __future__ import annotations

import html
import re
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "readme"
SKILL_COUNT = len(list(ROOT.glob("skills/*/SKILL.md")))

RECIPE_PATH = "recipes/git/commit-message.md"
SKILL_PATH = "skills/commit-message/SKILL.md"
COMMAND = "npx skills add Sagargupta16/agent-recipes"
REQUEST = "write the commit message for this"
LISTED = ["api-docs-generator", "commit-message", "root-cause-debug", "secret-scanner"]
AGENTS = ["Claude Code", "Codex", "Grok Build", "Copilot"]

THEMES = {
    "dark": {
        "canvas": "#0b1012",
        "paper": "#12191d",
        "edge": "rgba(255,255,255,.13)",
        "bar": "rgba(255,255,255,.15)",
        "text": "#eef2f5",
        "dim": "#9ba8b2",
        "accent": "#60a5fa",
        "tint": "rgba(96,165,250,.14)",
        "done": "#4ade80",
    },
    "light": {
        "canvas": "#f4f6f8",
        "paper": "#ffffff",
        "edge": "rgba(11,16,18,.16)",
        "bar": "rgba(11,16,18,.13)",
        "text": "#10181d",
        "dim": "#56636d",
        "accent": "#2563eb",
        "tint": "rgba(37,99,235,.09)",
        "done": "#15803d",
    },
}

SANS = (
    "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
)
MONO = (
    "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
)

Box = tuple[float, float, float, float]


# --------------------------------------------------------------- words from the repo


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def wrap(text: str, width: int) -> list[str]:
    lines = [""]
    for word in text.split():
        if lines[-1] and len(lines[-1]) + 1 + len(word) > width:
            lines.append("")
        lines[-1] = f"{lines[-1]} {word}".strip()
    return lines


def cut(text: str, width: int) -> str:
    return text if len(text) <= width else wrap(text, width - 3)[0].rstrip(",.") + "..."


def description(name: str) -> str:
    """What an agent sees of a skill at the start."""
    found = re.search(
        r"^description: >-\n  (.+)$", read(f"skills/{name}/SKILL.md"), re.MULTILINE
    )
    assert found, f"skills/{name} has no description"
    return found[1]


recipe = read(RECIPE_PATH)
STEPS = re.findall(r"^## (\d\. .+)$", recipe, re.MULTILINE)
found = re.search(r"### Output\n\n```\n(.+?)\n\ngit commit", recipe, re.DOTALL)
assert found, f"{RECIPE_PATH} has no worked example"
SUBJECT, REASON, CLOSES = found[1].split("\n\n")
SECTIONS = [
    "Commit Message",
    "When to Use",
    "The Prompt",
    "Example",
    "Customization Tips",
    "Tags",
]
assert len(STEPS) == 4, f"{RECIPE_PATH} has another number of steps"
assert all(re.search(rf"^##? {name}$", recipe, re.MULTILINE) for name in SECTIONS)


# ------------------------------------------------------------------------ one picture


def num(value: float) -> str:
    return f"{value:.4f}".rstrip("0").rstrip(".")


def say(x: float, y: float, text: str, kind: str = "", anchor: str = "") -> str:
    label = f' class="{kind}"' if kind else ""
    place = f' text-anchor="{anchor}"' if anchor else ""
    return f'<text{label} x="{num(x)}" y="{num(y)}"{place}>{html.escape(text)}</text>'


def pair(
    x: float, y: float, kind: str, first: str, second: str, kinds: tuple[str, str]
) -> str:
    """Two texts in one line, the second right behind the first in every font."""
    return (
        f'<text class="{kind}" x="{num(x)}" y="{num(y)}"><tspan class="{kinds[0]}">{first}</tspan>'
        f'<tspan class="{kinds[1]}" dx="7">{html.escape(second)}</tspan></text>'
    )


class Picture:
    def __init__(
        self, ident: str, theme: str, phone: bool, clock: float, clear: float
    ) -> None:
        self.ident = ident
        self.color = THEMES[theme]
        self.width = 340 if phone else 880
        self.clock = clock
        self.clear = clear
        self.parts: list[str] = []

    def add(self, *parts: str) -> None:
        self.parts.extend(parts)

    def track(self, name: str, points: list[tuple], jump: bool = False) -> str:
        """One attribute over the whole loop. It holds a value or eases to the next one."""
        points = [*points, (self.clock, points[-1][1])]
        times = ";".join(num(at / self.clock) for at, _ in points)
        values = ";".join(
            " ".join(map(num, value)) if isinstance(value, tuple) else num(value)
            for _, value in points
        )
        mode = 'calcMode="discrete"'
        if not jump:
            eases = [
                "0 0 1 1" if a[1] == b[1] else ".3 .7 .2 1" for a, b in pairwise(points)
            ]
            mode = f'calcMode="spline" keySplines="{";".join(eases)}"'
        return (
            f'<animate attributeName="{name}" dur="{num(self.clock)}s" repeatCount="indefinite" '
            f'keyTimes="{times}" values="{values}" {mode}/>'
        )

    def enter(
        self, at: float, content: str, back: tuple[float, float] | None = None
    ) -> str:
        """There at rest, gone at the clear, in again at its beat. `back` dims it for a while."""
        points = [
            (0, 1),
            (self.clear, 1),
            (self.clear + 0.3, 0),
            (at, 0),
            (at + 0.3, 1),
        ]
        if back:
            start, end = back
            points += [(start, 1), (start + 0.3, 0.4), (end, 0.4), (end + 0.3, 1)]
        return f'<g opacity="1">{self.track("opacity", points)}{content}</g>'

    def carry(
        self, leave: float, start: Box, place: Box, content: str, late: float = 0
    ) -> str:
        """Like enter, but it travels with the frame from one box to its own place."""
        gone, way = self.clear + 0.3, (start[0] - place[0], start[1] - place[1])
        shown = [
            (0, 1),
            (self.clear, 1),
            (gone, 0),
            (leave + late, 0),
            (leave + 0.3 + late, 1),
        ]
        moves = [(0, (0, 0)), (gone, (0, 0)), (gone + 0.01, way), (leave, way)]
        moves.append((leave + 0.6, (0, 0)))
        slide = self.track("transform", moves).replace(
            "<animate ", '<animateTransform type="translate" ', 1
        )
        return f'<g opacity="1">{self.track("opacity", shown)}{slide}{content}</g>'

    def pick(self, at: float) -> str:
        """Shown from the moment of a choice."""
        gone = self.clear + 0.3
        return self.track(
            "opacity", [(0, 1), (gone, 1), (gone + 0.01, 0), (at, 0), (at + 0.15, 1)]
        )

    def typed(
        self, name: str, box: Box, beat: Box, count: int, content: str, stays: bool
    ) -> str:
        """Uncovers a line character by character. beat: start, end, gone, back."""
        x, y, width, height = box
        start, end, gone, back = beat
        steps = [
            (start + (end - start) * i / count, width * i / count)
            for i in range(1, count + 1)
        ]
        clip = [(0, width), (back, 0), *steps] if stays else [(0, 0), *steps, (gone, 0)]
        shown = [(0, 1), (gone, 1), (gone + 0.3, 0), (back, 0), (back + 0.02, 1)]
        fade = self.track("opacity", shown) if stays else ""
        ident = f"{self.ident}-{name}"
        return (
            f'<clipPath id="{ident}"><rect x="{num(x)}" y="{num(y)}" width="{num(clip[0][1])}" '
            f'height="{num(height)}">{self.track("width", clip, jump=True)}</rect></clipPath>'
            f'<g clip-path="url(#{ident})"><g opacity="1">{fade}{content}</g></g>'
        )

    def frame(self, stops: list[tuple[float, Box]]) -> str:
        """The one blue frame: it fades in at the first stop and moves on to the others."""
        rest, gone = stops[-1][1], self.clear + 0.3
        shown = stops[0][0]
        moves = self.track(
            "opacity",
            [(0, 1), (self.clear, 1), (gone, 0), (shown - 0.3, 0), (shown, 1)],
        )
        for i, name in enumerate(("x", "y", "width", "height")):
            points = [(0, rest[i]), (gone, rest[i]), (gone + 0.01, stops[0][1][i])]
            for (_, before), (at, box) in pairwise(stops):
                points += [(at - 0.6, before[i]), (at, box[i])]
            if len({value for _, value in points}) > 1:
                moves += self.track(name, points)
        return self.box(
            rest, 6, "tint", f'{self.color["accent"]}" stroke-width="1.5', moves
        )

    def box(
        self, box: Box, radius: float, fill: str, stroke: str = "", inside: str = ""
    ) -> str:
        x, y, width, height = map(num, box)
        return (
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{num(radius)}" '
            f'fill="{self.color[fill]}" stroke="{stroke or self.color["edge"]}"'
            f"{f'>{inside}</rect>' if inside else '/>'}"
        )

    def line(
        self, path: str, color: str = "edge", width: float = 1, fill: str = "none"
    ) -> str:
        return (
            f'<path d="{path}" fill="{self.color.get(fill, fill)}" stroke="{self.color[color]}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def check(self, x: float, y: float) -> str:
        return self.line(f"M{num(x)} {num(y)}l3.6 3.8 7-8", "done", 2.2)

    def bars(self, x: float, y: float, *widths: float, gap: float = 9) -> str:
        """Lines of text too small to read."""
        return "".join(
            f'<rect x="{num(x)}" y="{num(y + i * gap)}" width="{num(width)}" height="3" '
            f'rx="1.5" fill="{self.color["bar"]}"/>'
            for i, width in enumerate(widths)
        )

    def write(
        self, name: str, height: float, title: str, about: str, sizes: dict
    ) -> None:
        width, color, ident = self.width, self.color, self.ident
        size = "".join(f".{key}{{font-size:{value}px}}" for key, value in sizes.items())
        body = "\n".join(self.parts)
        text = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{num(height)}" '
            f'viewBox="0 0 {width} {num(height)}" role="img" '
            f'aria-labelledby="{ident}-t {ident}-d">\n'
            f'<title id="{ident}-t">{html.escape(title)}</title>\n'
            f'<desc id="{ident}-d">{html.escape(about)}</desc>\n'
            f"<style>text{{font-family:{SANS};fill:{color['text']}}}.m{{font-family:{MONO}}}"
            f".d{{fill:{color['dim']}}}.a{{fill:{color['accent']}}}.b{{font-weight:600}}{size}"
            f"</style>\n{self.box((0.5, 0.5, width - 1, height - 1), 14, 'canvas')}\n{body}\n</svg>\n"
        )
        (OUT / f"{name}.svg").write_bytes(text.encode("utf-8"))
        print(f"{name}.svg: {len(text.encode('utf-8')) / 1024:.1f} KB")


# ---------------------------------------------------------------------------- install
#
# clock 14 s, opens on the finished state
#   0.0 -  0.9  rest: the whole story
#   1.4 -  2.9  the command types in
#   3.1 -  4.7  "Found N skills", the list, the pick lands
#   5.0 -  6.1  the agents, the pick lands
#   6.3 -  6.9  Installed 1 skill, with its check
#   7.4 -  9.2  the request types in and is sent
#   9.2 -  9.8  the blue frame takes the skill over to the agent: loaded
#  10.2 - 10.5  the commit message, then rest


def install(theme: str, phone: bool) -> None:
    pic = Picture("in", theme, phone, clock=14, clear=0.9)
    dim, edge = pic.color["dim"], pic.color["edge"]
    if phone:
        x, y, width, ax, awidth = 10, 10, 320, 10, 320
        head, lead, gap, row, pad, mono = 36, 25, 26, 21, 14, 11
        columns, line, space, field_h = 41, 17, 12, 32
        sizes = {"t": 14, "s": 11, "c": 11, "n": 11, "r": 12.5, "k": 11}
    else:
        x, y, width, ax, awidth = 20, 20, 392, 428, 432
        head, lead, gap, row, pad, mono = 40, 29, 32, 24, 16, 13
        columns, line, space, field_h = 52, 20, 16, 34
        sizes = {"t": 15, "s": 12.5, "c": 13, "n": 12, "r": 13.5, "k": 12.5}

    # Where the lines of the terminal stand.
    ys = [y + head + lead]
    for kind in "ssrrrsrrrsr":
        ys.append(ys[-1] + (gap if kind == "s" else row))
    ink, char, mid = x + pad, 0.6 * mono, 0.34 * mono
    rail, word = ink + 5, ink + (18 if phone else 22)
    dot, option = word + 5, word + (17 if phone else 20)
    bottom = ys[-1] + (20 if phone else 26)

    # Where the parts of the answer stand.
    ay = bottom + 10 if phone else y
    left, right = ax + pad - 2, ax + awidth - pad + 2
    bubble: Box = (right - (214 if phone else 236), ay + head + space, right, field_h)
    bubble = (bubble[0], bubble[1], right - bubble[0], field_h)
    chip: Box = (left, bubble[1] + field_h + space, 197 if phone else 218, field_h - 5)
    message = [(text, "m n b") for text in wrap(SUBJECT, columns)] + [("", "")]
    message += [(text, "m n d") for text in wrap(REASON, columns)] + [
        ("", ""),
        (CLOSES, "m n d"),
    ]
    note: Box = (
        left,
        chip[1] + chip[3] + space,
        right - left,
        len(message) * line + 16,
    )
    field: Box = (left, note[1] + note[3] + space, right - left, field_h)
    end = field[1] + field_h + 12
    bottom = bottom if phone else max(bottom, end)

    def step(at: float, text: str) -> str:
        mark = f"M{num(rail)} {num(at - mid - 5)}l5 5-5 5-5-5z"
        return pic.line(mark, "dim", 1.3) + say(word, at, text, "m c")

    def choice(at: float, text: str, picked: float = 0) -> str:
        spot = f'<circle cx="{num(dot)}" cy="{num(at - mid)}" r="4.3"'
        out = f'{spot} fill="none" stroke="{dim}" stroke-width="1.3"/>'
        if picked:
            out += f'{spot} fill="{pic.color["accent"]}">{pic.pick(picked)}</circle>'
        return out + say(option, at, text, "m c" if picked else "m c d")

    def joint(a: float, b: float) -> str:
        return pic.line(f"M{num(rail)} {num(a + 4)}V{num(b - 10)}", width=1.3)

    def band(at: float) -> Box:
        return (word - 5, at - mid - row / 2 + 1, x + width - pad - word + 10, row - 2)

    for px, py, size, height, title, where in (
        (x, y, width, bottom - y, "Install once", "your terminal"),
        (
            ax,
            ay,
            awidth,
            (end if phone else bottom) - ay,
            "Then just ask",
            "your agent",
        ),
    ):
        pic.add(
            pic.box((px, py, size, height), 10, "paper"),
            f'<path d="M{px} {num(py + head + 0.5)}h{size}" stroke="{edge}"/>',
            say(px + pad, py + head / 2 + 5, title, "t b"),
            say(px + size - pad, py + head / 2 + 5, where, "s d", "end"),
        )
    # The frame lies under the words.
    stops = [
        (3.85, band(ys[3])),
        (4.5, band(ys[4])),
        (5.9, band(ys[7])),
        (6.9, band(ys[11])),
    ]
    pic.add(pic.frame([*stops, (9.8, chip)]))
    start = ink + 2 * char
    pic.add(
        say(ink, ys[0], "$", "m c a"),
        pic.typed(
            "command",
            (start - 1, ys[0] - mono - 3, len(COMMAND) * char + 14, mono + 10),
            (1.4, 2.9, 0.9, 1.25),
            len(COMMAND),
            say(start, ys[0], COMMAND, "m c b"),
            stays=True,
        ),
        pic.enter(3.1, step(ys[1], f"Found {SKILL_COUNT} skills")),
        pic.enter(
            3.4,
            joint(ys[1], ys[2])
            + step(ys[2], "Select skills to install")
            + joint(ys[2], ys[6])
            + choice(ys[3], "class-to-hooks")
            + choice(ys[4], "commit-message", 4.5)
            + choice(ys[5], "coverage-gap-finder"),
        ),
        pic.enter(
            5.0,
            step(ys[6], "Which agents do you want to install to?")
            + joint(ys[6], ys[10])
            + choice(ys[7], "Claude Code", 5.9)
            + choice(ys[8], "Codex")
            + choice(ys[9], "Cursor"),
        ),
        pic.enter(
            6.3,
            step(ys[10], "Installed 1 skill")
            + joint(ys[10], ys[11] + 12)
            + pic.check(word, ys[11] - mid)
            + say(option, ys[11], "commit-message (copied)", "m c"),
        ),
    )
    low = field[1] + field_h / 2 + 4.6
    hint = [(0, 1), (7.38, 1), (7.4, 0), (8.9, 0), (9.2, 1)]
    icon_x, icon_y = chip[0] + 11, chip[1] + chip[3] / 2
    icon = f"M{num(icon_x)} {num(icon_y - 6.5)}h6l4 4v9h-10zm6 0v4h4"
    pic.add(
        pic.box(field, field_h / 2, "canvas"),
        f'<g opacity="1">{pic.track("opacity", hint)}'
        f"{say(left + 16, low, 'Ask for anything', 'r d')}</g>",
        pic.typed(
            "request",
            (left + 12, field[1] + 2, bubble[2], field_h - 4),
            (7.4, 8.7, 8.9, 0),
            len(REQUEST),
            say(left + 16, low, REQUEST, "r"),
            stays=False,
        ),
        pic.enter(
            8.9,
            pic.box(bubble, 12, "canvas")
            + say(
                bubble[0] + bubble[2] / 2,
                bubble[1] + field_h / 2 + 4.6,
                REQUEST,
                "r",
                "middle",
            ),
        ),
        pic.carry(
            9.2,
            (option, ys[11], 0, 0),
            (icon_x + 18, icon_y + 4.4, 0, 0),
            pic.line(icon, "accent", 1.3)
            + pair(
                icon_x + 18,
                icon_y + 4.4,
                "k",
                "commit-message",
                "skill loaded",
                ("m b", "d"),
            ),
        ),
        pic.enter(
            10.2,
            pic.box(note, 8, "canvas")
            + "".join(
                say(left + 13, note[1] + 22 + i * line, text, kind)
                for i, (text, kind) in enumerate(message)
                if text
            ),
        ),
    )
    pic.write(
        f"install-{theme}{'-phone' if phone else ''}",
        end + 10 if phone else bottom + 20,
        "Install a recipe once, then just ask",
        f"In a terminal, {COMMAND} finds {SKILL_COUNT} skills. The commit-message skill and Claude Code are "
        "picked, and one skill is installed. In the agent, someone asks for the commit message of "
        f"a change. The agent loads the commit-message skill and answers with: {SUBJECT}.",
        sizes,
    )


# ----------------------------------------------------------------------- how it works
#
# clock 12 s, opens on the finished state
#   0.0 -  0.8  rest: the whole path
#   1.3 -  2.3  the frame lights The Prompt in the recipe
#   2.3 -  3.4  it moves over and becomes the instructions in SKILL.md
#   3.4 -  4.5  the frame shrinks to the name and the description
#   4.5 -  6.2  only that line goes into the agent, next to those of other skills
#   6.2 -  7.8  a request arrives, the frame closes on the line that fits
#   7.8 -  8.9  the full instructions load
#   9.1 - 12.0  the result, then rest


def how_it_works(theme: str, phone: bool) -> None:
    pic = Picture("how", theme, phone, clock=12, clear=0.8)
    if phone:
        x1 = x2 = x3 = 12
        w1 = w2 = w3 = 316
        pad, block_h, small, row, bubble_w = 12, 62, 15, 23, 214
        sizes = {"t": 14, "s": 11.5, "f": 10.5, "p": 11, "e": 11, "q": 11, "r": 12}
    else:
        x1, w1, x2, w2, x3, w3 = 24, 196, 240, 210, 470, 386
        pad, block_h, small, row, bubble_w = 14, 136, 15, 26, 230
        sizes = {"t": 15, "s": 12.5, "f": 11, "p": 12, "e": 11, "q": 11.5, "r": 13}

    def page(x: float, y: float, width: float, height: float) -> str:
        """A sheet with its corner turned down."""
        sheet = f"M{x} {num(y)}h{width - 14}l14 14v{num(height - 14)}h-{width}z"
        fold = f"M{x + width - 14} {num(y)}v14h14"
        return pic.line(sheet, fill="paper") + pic.line(fold)

    def heading(
        x: float, y: float, width: float, number: str, title: str, note: str
    ) -> None:
        kind = "m f d" if "/" in note else "s d"
        place = (
            (x + width, y - 16, note, kind, "end") if phone else (x, y - 17, note, kind)
        )
        pic.add(
            pair(x, y - 16 if phone else y - 37, "t b", number, title, ("d", "")),
            say(*place),
        )

    def inside(x: float, y: float) -> Box:
        """The place of the prompt in a sheet."""
        return (x + pad - 6, y, (w1 if x == x1 else w2) - 2 * pad + 12, block_h)

    def steps(box: Box, form: str) -> str:
        """The four parts of the prompt look the same wherever they are."""
        x, y, width = box[0] + 8, box[1] + 18, box[2] - 16
        long = ((1, 0.74), (0.9, 0.6), (1, 0.5), (0.94, 0.7))
        out = ""
        for i, text in enumerate(STEPS):
            if form == "sheet":
                at = (x, y + i * 32)
                out += pic.bars(
                    x, at[1] + 7, *(width * part for part in long[i]), gap=7
                )
            elif form == "grid":
                at = (x + i % 2 * 146, y + i // 2 * 27)
                out += pic.bars(at[0], at[1] + 7, 124 * long[i][0])
            else:
                at = (x, y + i * 20)
                out += pic.bars(x + 146, at[1] - 5.5, (width - 152) * long[i][0])
            out += say(*at, text, "m p")
        return out

    # 1. The recipe is always there: the rest is made from it.
    y1 = 42 if phone else 76
    ink = x1 + pad
    rows = [21, 50, 82, 172] if phone else [24, 72, 137, 304, 332, 360]
    end1 = y1 + (184 if phone else 374)
    prompt = inside(x1, y1 + (91 if phone else 147))
    heading(x1, y1, w1, "1", "Recipe", RECIPE_PATH)
    pic.add(
        page(x1, y1, w1, end1 - y1),
        "".join(
            say(ink, y1 + at, f"{'##' if i else '#'} {name}", "m p b")
            for i, (at, name) in enumerate(zip(rows, SECTIONS))
        ),
        pic.bars(ink, y1 + rows[0] + 9, *((270,) if phone else (160, 118))),
    )
    for i, width in enumerate((236,) if phone else (146, 120, 138)):
        at = y1 + rows[1] + 11 + i * 10
        bullet = f'<circle cx="{ink + 2}" cy="{at + 1.5}" r="1.6" fill="{pic.color["dim"]}"/>'
        pic.add(bullet + pic.bars(ink + 9, at, width))
    if not phone:
        pic.add(
            pic.bars(ink, y1 + rows[3] + 9, 132) + pic.bars(ink, y1 + rows[4] + 9, 150)
        )
    pic.add(pic.box(prompt, 6, "canvas"))

    # 2. The skill: name and description on top, the same prompt below.
    y2 = end1 + 38 if phone else y1
    ink2 = x2 + pad
    about = description("commit-message")
    if phone:
        name_y, about_y = y2 + 36, y2 + 52
        label = "description: "
        words = wrap(label + about, 43)[:2]
        words[1] = wrap(words[1], 40)[0].rstrip(",.") + "..."
        words[0] = words[0].removeprefix(label)
    else:
        name_y, about_y = y2 + 41, y2 + 76
        words = wrap(about, 27)[:5]
        words[4] = words[4].rstrip(",.") + "..."
    top: Box = (
        x2 + pad - 6,
        name_y - 16,
        w2 - 2 * pad + 12,
        about_y + (len(words) - 1) * small - name_y + 25,
    )
    front_end = top[1] + top[3] + 12
    body = inside(x2, front_end + (7 if phone else 32))
    end2 = body[1] + block_h + 8 if phone else end1
    heading(x2, y2, w2, "2", "Skill", SKILL_PATH)
    pic.add(page(x2, y2, w2, end2 - y2))
    if phone:
        lines = pair(ink2, about_y, "m p", "description:", words[0], ("b", "d"))
        lines += say(ink2, about_y + small, words[1], "m p d")
    else:
        lines = say(ink2, name_y + 19, "description:", "m p b")
        lines += "".join(
            say(ink2, about_y + i * small, text, "m e d")
            for i, text in enumerate(words)
        )

    ends = say(ink2, body[1] - 5, f"# {SECTIONS[0]}", "m p b")
    ends += say(ink2, end2 - 30, "---", "m p d") + pic.bars(ink2, end2 - 19, 166)

    # 3. The agent: one line per skill at the start, the whole text once one fits.
    y3 = end2 + 38 if phone else y1
    ink3, right = x3 + pad, x3 + w3 - pad
    listed: Box = (
        ink3 - 6,
        y3 + (29 if phone else 32),
        right - ink3 + 12,
        row * len(LISTED) + 2,
    )
    match: Box = (
        listed[0],
        listed[1] + 1 + row * LISTED.index("commit-message"),
        listed[2],
        row,
    )
    bubble: Box = (
        right - bubble_w,
        listed[1] + listed[3] + 9,
        bubble_w,
        28 if phone else 30,
    )
    label_y = bubble[1] + bubble[3] + (22 if phone else 28)
    loaded: Box = (listed[0], label_y + 9, listed[2], block_h if phone else 88)
    result_y = loaded[1] + loaded[3] + (22 if phone else 26)
    end3 = result_y + 29 if phone else end1
    heading(x3, y3, w3, "3", "Your agent", "picks the one that fits, by itself")
    stops = [
        (1.6, prompt),
        (2.9, body),
        (4.0, top),
        (5.1, listed),
        (7.2, match),
        (8.4, loaded),
    ]
    pic.add(
        pic.box((x3, y3, w3, end3 - y3), 10, "paper"),
        pair(
            ink3,
            y3 + 21,
            "s",
            "At the start",
            "only names and descriptions",
            ("b", "d"),
        ),
        pair(
            ink3,
            label_y,
            "s",
            "When one fits",
            "its full instructions load",
            ("b", "d"),
        ),
        pic.box(loaded, 6, "canvas"),
        pic.frame(stops),
        steps(prompt, "grid" if phone else "sheet"),
        pic.carry(2.3, prompt, body, steps(body, "grid" if phone else "sheet")),
        pic.enter(
            3.5,
            say(ink2, name_y - 17, "---", "m p d")
            + say(ink2, name_y, "name: commit-message", "m p b")
            + lines
            + say(ink2, front_end, "---", "m p d"),
        ),
    )
    lines_of = {}
    for i, name in enumerate(LISTED):
        at = listed[1] + 1 + row * i + row / 2 + 4
        text = cut(description(name), 31 if phone else 38)
        column = ink3 + (128 if phone else 142)
        lines_of[name] = say(ink3, at, name, "m p") + say(column, at, text, "q d")
    chosen = lines_of.pop("commit-message")
    if not phone:
        pic.add(pic.enter(2.8, ends))
    pic.add(
        pic.carry(4.5, top, match, chosen, late=0.15),
        pic.enter(5.0, "".join(lines_of.values()), back=(7.0, 9.0)),
        pic.enter(
            6.2,
            pic.box(bubble, 11, "canvas")
            + say(
                bubble[0] + bubble_w / 2,
                bubble[1] + bubble[3] / 2 + 4.5,
                REQUEST,
                "r",
                "middle",
            ),
        ),
        pic.enter(7.95, steps(loaded, "grid" if phone else "row")),
        pic.enter(
            9.1,
            pic.check(ink3 + 1, result_y - 4)
            + "".join(
                say(ink3 + 21, result_y + i * 17, text, "m p b")
                for i, text in enumerate(wrap(SUBJECT, 28))
            ),
        ),
    )

    # The agents it works in.
    foot = end3 + (25 if phone else 32)
    x = x3
    pic.add(say(x, foot + 4.3, "Works in", "s d"))
    x += 53 if phone else 66
    for name in AGENTS:
        width = len(name) * (5.8 if phone else 6.4) + (12 if phone else 20)
        pic.add(
            pic.box((x, foot - 12, width, 24), 12, "paper")
            + say(x + width / 2, foot + 4, name, "q", "middle")
        )
        x += width + (5 if phone else 8)
    if not phone:
        pic.add(
            say(
                x1,
                foot + 4.3,
                "build-skills.sh writes the skill from the recipe",
                "s d",
            )
        )
    pic.write(
        f"how-it-works-{theme}{'-phone' if phone else ''}",
        foot + (23 if phone else 30),
        "How a recipe reaches your agent",
        f"The prompt of {RECIPE_PATH} becomes the instructions of {SKILL_PATH}, below a name and a "
        "description. At the start the agent holds only names and descriptions. When a request "
        "fits one, it loads the full instructions of that skill and does the task. Works in "
        f"{', '.join(AGENTS)}.",
        sizes,
    )


for theme_name in THEMES:
    for is_phone in (False, True):
        install(theme_name, is_phone)
        how_it_works(theme_name, is_phone)
