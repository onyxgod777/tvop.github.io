// Build-time KaTeX renderer for the Golden Pi Wiki.
//
// Reads a JSON array of {tex, display} from stdin and writes a JSON array of
// {html} to stdout. Called once per page by hooks/katex_render.py; the math is
// baked into the HTML at build time so no browser JavaScript is needed to see
// typeset equations.
//
// throwOnError:false renders a readable error box (with the source TeX) instead
// of throwing, so a single bad expression can never blank a whole page.

const katex = require("katex");

let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => (input += chunk));
process.stdin.on("end", () => {
  let items;
  try {
    items = JSON.parse(input);
  } catch (e) {
    process.stderr.write("katex_cli: bad JSON on stdin: " + e + "\n");
    process.exit(1);
  }

  const out = items.map((item) => {
    try {
      return {
        html: katex.renderToString(item.tex, {
          displayMode: !!item.display,
          throwOnError: false,
          strict: false,
          trust: false,
        }),
      };
    } catch (e) {
      // Should not happen with throwOnError:false, but never blank a page.
      return { html: escapeHtml(item.tex), error: String(e) };
    }
  });

  process.stdout.write(JSON.stringify(out));
});

function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}
