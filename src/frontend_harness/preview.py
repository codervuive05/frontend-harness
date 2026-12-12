"""Render an offline specimen for the bundled direction catalog."""

from html import escape


STYLE = """
* { box-sizing: border-box; }
body { margin: 0; padding: clamp(16px, 5vw, 64px); background: #e8eaec; color: #222; font: 16px/1.55 system-ui, sans-serif; }
main { max-width: 72rem; margin: auto; }
.examples { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 24rem), 1fr)); gap: 24px; }
article { padding: clamp(16px, 4vw, 32px); border-radius: 12px; color: var(--text); background: var(--canvas); min-width: 0; overflow-wrap: anywhere; }
h2 { font-family: var(--heading), serif; font-size: clamp(1.4rem, 3vw, 2.25rem); line-height: 1.2; }
.sample { font-family: var(--body), sans-serif; background: var(--surface); padding: 16px; }
.muted { color: var(--muted); }
summary { width: fit-content; background: var(--action); color: var(--action-text); border-radius: 6px; padding: 8px 12px; cursor: pointer; }
summary:focus-visible { outline: 3px solid var(--text); outline-offset: 3px; }
dl { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
dd { margin: 0; font: 0.9rem monospace; }
.swatch { display: inline-block; inline-size: 1em; block-size: 1em; background: var(--swatch); border: 1px solid #777; vertical-align: middle; margin-inline-end: 0.35em; }
"""


def specimen(item: dict) -> str:
    palette = item["palette"]
    typography = item["typography"]
    variables = " ".join(f"--{role.replace('_', '-')}: {color};" for role, color in palette.items())
    variables += f' --heading: "{typography["heading"]}"; --body: "{typography["body"]}";'
    swatches = "".join(
        f'<div><dt>{escape(role)}</dt><dd><span class="swatch" style="--swatch: {escape(color)}"></span>'
        f'{escape(color)}</dd></div>'
        for role, color in palette.items()
    )
    contrast = "".join(
        f'<li>{escape(pair["foreground"])} / {escape(pair["background"])} · {pair["ratio"]:.2f}:1</li>'
        for pair in item["text_contrast"]
    )
    fonts = ", ".join(escape(font) for font in dict.fromkeys(typography.values()))
    return f"""
<article data-id="{escape(item['id'], quote=True)}" style="{escape(variables, quote=True)}">
  <p>{escape(item['id'])} · {escape(item.get('library_status', item.get('status', 'curated example')))}</p>
  <h2>{escape(item["context"].capitalize())}</h2>
  <div class="sample">
    <strong>Mẫu nội dung tiếng Việt</strong>
    <p>Cập nhật thông tin và kiểm tra trạng thái trước khi tiếp tục.</p>
    <p class="muted">{fonts}</p>
  </div>
  <dl>{swatches}</dl>
  <p>{escape(item["distribution"])}</p>
  <p>{escape(item["layout"])}</p>
  <details><summary>Xem độ tương phản</summary><ul>{contrast}</ul></details>
</article>"""


def preview(design_catalog: dict) -> str:
    cards = "".join(specimen(item) for item in design_catalog["examples"])
    return f"""<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mẫu hướng thiết kế</title>
  <style>{STYLE}</style>
</head>
<body><main>
  <h1>Mẫu hướng thiết kế</h1>
  <p>Trang dùng font có sẵn trên máy. Hãy kiểm tra font được tải trong dự án trước khi chốt.</p>
  <section class="examples" aria-label="Các hướng thiết kế">{cards}
  </section>
</main></body>
</html>
"""
