"""Render LaTeX to KaTeX HTML at build time.

pymdownx.arithmatex (generic:true) turns $..$ / $$..$$ into \(..\) / \[..\]
wrapped in span/div.arithmatex. This hook replaces those with server-rendered
KaTeX HTML (calling hooks/katex_cli.js once per page), so typeset equations are
baked into the static HTML and depend on no browser JavaScript, CDN or network
request at view time.

The KaTeX CSS and fonts are self-hosted under assets/stylesheets/.
"""

import html as html_mod
import json
import re
import subprocess
from pathlib import Path

_ROOT = Path(__file__).parent.parent

# arithmatex generic output: <span class="arithmatex">\(..\)</span> for inline,
# <div class="arithmatex">\[..\]</div> for display (may span lines).
_INLINE = re.compile(r'<span class="arithmatex">\\\((.*?)\\\)</span>', re.S)
_DISPLAY = re.compile(r'<div class="arithmatex">\\\[(.*?)\\\]</div>', re.S)

_PH_INLINE = "@@KATEX_INLINE_{}@@"
_PH_DISPLAY = "@@KATEX_DISPLAY_{}@@"
_PH_RE = re.compile(r"@@KATEX_(?:INLINE|DISPLAY)_(\d+)@@")


def _render(items):
    """items: list of (tex, display) -> list of rendered HTML strings."""
    if not items:
        return []
    script = _ROOT / "hooks" / "katex_cli.js"
    payload = json.dumps([{"tex": tex, "display": disp} for tex, disp in items])
    proc = subprocess.run(
        ["node", str(script)],
        input=payload.encode("utf-8"),
        capture_output=True,
        cwd=str(_ROOT),
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "katex_cli.js failed:\n" + proc.stderr.decode("utf-8", "replace")
        )
    results = json.loads(proc.stdout.decode("utf-8", "replace"))
    return [r.get("html", "") for r in results]


def on_page_content(html, page, config, files):
    inline, display = [], []

    def grab_inline(m):
        inline.append(html_mod.unescape(m.group(1)))
        return _PH_INLINE.format(len(inline) - 1)

    def grab_display(m):
        display.append(html_mod.unescape(m.group(1)))
        return _PH_DISPLAY.format(len(display) - 1)

    html = _DISPLAY.sub(grab_display, html)
    html = _INLINE.sub(grab_inline, html)

    if not inline and not display:
        return html

    rendered = _render([(t, False) for t in inline] + [(t, True) for t in display])

    def put(m):
        idx = int(m.group(1))
        kind = "DISPLAY" if m.group(0).startswith("@@KATEX_DISPLAY") else "INLINE"
        base = len(inline) if kind == "DISPLAY" else 0
        return rendered[base + idx]

    return _PH_RE.sub(put, html)
