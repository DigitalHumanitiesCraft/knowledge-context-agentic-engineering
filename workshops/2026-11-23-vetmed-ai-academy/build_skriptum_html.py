"""Join Skriptum chapter files into one styled HTML file for import into Google Docs.

Usage: python build_html.py <output.html> <placeholders.json> <file1.md> <file2.md> ...
YAML frontmatter and HTML comments are dropped. Each file is converted on its own, so its
footnotes stand at the end of that file's part. A placeholder from the JSON map is inserted
after the first heading with that exact text.

The look follows the DHCraft design tokens (brand-assets/web/design.md): Sora for headings,
Instrument Sans for text, ink #1e2749, link #5b3a78, accent #8a4fa3, band #f6f4ec.
Google Docs keeps inline styles on import far more reliably than a style sheet, so every
style is written onto the element. Quotes, code and placeholders become one-cell tables,
because Docs drops borders and backgrounds of plain block elements.
"""
import hashlib
import io
import json
import re
import sys

import markdown

INK, SOFT, LINK, ACCENT, BAND, LINE = "#1e2749", "#576078", "#5b3a78", "#8a4fa3", "#f6f4ec", "#dedce4"
TEXT = f"font-family:Instrument Sans;font-size:11pt;color:{INK};line-height:1.35"
DISPLAY = "font-family:Sora"
MONO = "font-family:Consolas"
STYLES = {
    "h1": f"{DISPLAY};font-size:26pt;font-weight:700;color:{INK};margin-top:0;margin-bottom:14pt",
    "h2": f"{DISPLAY};font-size:20pt;font-weight:600;color:{LINK};margin-top:0;margin-bottom:8pt;page-break-before:always",
    "h3": f"{DISPLAY};font-size:14pt;font-weight:600;color:{INK};margin-top:20pt;margin-bottom:6pt;page-break-after:avoid",
    "h4": f"{DISPLAY};font-size:11.5pt;font-weight:600;color:{SOFT};margin-top:14pt;margin-bottom:3pt;page-break-after:avoid",
    "ul": "margin-top:0;margin-bottom:7pt",
    "ol": "margin-top:0;margin-bottom:7pt",
    "p": f"{TEXT};margin-top:0;margin-bottom:7pt",
    "li": f"{TEXT};margin-top:0;margin-bottom:3pt",
    "a": f"color:{LINK}",
    "code": f"{MONO};font-size:10pt;background-color:{BAND}",
    "th": f"{TEXT};font-size:9.5pt;font-weight:600;color:#ffffff;background-color:{INK};border:1pt solid {INK};padding:4pt 6pt;text-align:left",
    "td": f"{TEXT};font-size:9.5pt;border:1pt solid {LINE};padding:4pt 6pt;vertical-align:top",
}


def box(inner, background, bar):
    cell = f"background-color:{background};border:1pt solid {background};border-left:3pt solid {bar};padding:6pt 10pt"
    return f'<table data-box="1" style="border-collapse:collapse;width:100%"><tr><td data-box="1" style="{cell}">{inner}</td></tr></table>'


ADDRESS = re.compile(
    r"(?<![\w/@.])((?:https?://)?(?:[a-z0-9-]+\.)+(?:com|org|ai|io|at|de|net|dev|eu)(?:/[^\s<>„“”]*)?)", re.I
)


def linkify(html):
    """Turn bare web addresses in running text into links; code and existing links stay as they are."""
    parts, inside = re.split(r"(<[^>]+>)", html), 0
    for index, part in enumerate(parts):
        if part.startswith("<"):
            if re.match(r"<(a|code|pre)\b", part):
                inside += 1
            elif re.match(r"</(a|code|pre)>", part):
                inside -= 1
        elif not inside:

            def link(match):
                address = match.group(1)
                tail = re.search(r"[.,;:!?)\]]+$", address)
                tail = tail.group(0) if tail else ""
                address = address[: len(address) - len(tail)]
                target = address if address.lower().startswith("http") else "https://" + address
                return f'<a href="{target}">{address}</a>{tail}'

            parts[index] = ADDRESS.sub(link, part)
    return "".join(parts)


def code_box(match):
    lines = match.group(1).rstrip("\n").split("\n")
    lines = [re.sub(r"^ +", lambda m: "&nbsp;" * len(m.group(0)), line) for line in lines]
    inner = f'<p style="{MONO};font-size:9pt;color:{INK};line-height:1.3;margin:0">' + "<br>".join(lines) + "</p>"
    return box(inner, BAND, LINE)


out, placeholder_path, files = sys.argv[1], sys.argv[2], sys.argv[3:]
placeholders = json.load(io.open(placeholder_path, encoding="utf-8"))
unused = set(placeholders)
parts, words, texts, slides = [], 0, [], []
for path in files:
    text = io.open(path, encoding="utf-8").read()
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines, in_code = [], False
    source = text.strip().split("\n")
    for number, line in enumerate(source):
        if re.match(r"\[Zur Folie[^\]]*\]\([^)]+\)$", line) and not in_code:
            continue
        lines.append(line)
        if line.startswith("```"):
            in_code = not in_code
        match = re.match(r"#{2,4} (.+)$", line)
        if match and not in_code:
            following = next((s for s in source[number + 1:number + 3] if s.strip()), "")
            slide = re.match(r"\[Zur Folie[^\]]*\]\(([^)]+)\)$", following)
            if slide:
                # The marker holds an index, because linkify would turn an address inside it into a link.
                slides.append(slide.group(1))
                lines[-1] = line + f" [[FOLIE:{len(slides) - 1}]]"
            if match.group(1) in unused:
                unused.discard(match.group(1))
                lines += ["", placeholders[match.group(1)]]
    text = "\n".join(lines)
    words += len(text.split())
    html = markdown.markdown(text, extensions=["tables", "fenced_code", "footnotes", "sane_lists"])
    # A pasted page turns footnote anchors into links to the local build address, so references stay plain numbers.
    html = re.sub(r'<a class="footnote-ref" href="[^"]*">(\d+)</a>', r"\1", html)
    html = re.sub(r'(?:&#160;|\xa0)?<a class="footnote-backref"[^>]*>.*?</a>', "", html)
    html = linkify(html)
    html = html.replace('<div class="footnote">\n<hr />', '<div class="footnote"><h4>Anmerkungen</h4>')
    # Footnote text is set smaller and softer than the running text.
    html = re.sub(
        r'(<div class="footnote">.*?</div>)',
        lambda m: m.group(1).replace("<p>", f'<p style="{TEXT};font-size:9pt;color:{SOFT};margin:0 0 3pt 0">').replace("<li ", f'<li style="{TEXT};font-size:9pt;color:{SOFT}" '),
        html,
        flags=re.S,
    )
    parts.append(html)
    texts.append(text)
html = "\n".join(parts)

# The marker [[INHALT]] becomes a compact table of contents, one entry per chapter.
chapters, in_code = [], False
for line in "\n".join(texts).split("\n"):
    if line.startswith("```"):
        in_code = not in_code
    if in_code:
        continue
    line = re.sub(r" \[\[FOLIE:[^\]]+\]\]$", "", line)
    if line.startswith("## ") and line[3:] != "Einstieg":
        chapters.append([line[3:], []])
    elif line.startswith("### ") and chapters and chapters[-1][0] != "Glossar" and line[4:] != "Quellen und Weiterführendes":
        chapters[-1][1].append(line[4:])
TOC_LINE = f"font-family:Instrument Sans;font-size:9pt;color:{SOFT};line-height:1.2;margin:0"
TOC_HEAD = f"font-family:Instrument Sans;font-size:10pt;font-weight:600;color:{INK};line-height:1.2;margin:7pt 0 2pt 0"


def toc_column(part):
    return "".join(
        f'<p style="{TOC_HEAD}">{title}</p>' + "".join(f'<p style="{TOC_LINE}">{s}</p>' for s in sections)
        for title, sections in part
    )


# Two columns of about equal height; a chapter never splits across them.
half, count, split = sum(len(s) + 2 for _, s in chapters) / 2, 0, len(chapters)
for position, (_, sections) in enumerate(chapters):
    if count + (len(sections) + 2) / 2 > half:
        split = position
        break
    count += len(sections) + 2
TOC_CELL = "vertical-align:top;border:none;padding:0 12pt 0 0;width:50%"
toc_html = (
    "<h3>Inhalt</h3>"
    f'<table data-toc="1" style="border-collapse:collapse;width:100%;border:none"><tr>'
    f'<td style="{TOC_CELL}">{toc_column(chapters[:split])}</td>'
    f'<td style="{TOC_CELL}">{toc_column(chapters[split:])}</td>'
    "</tr></table>"
)
html = html.replace("<p>[[INHALT]]</p>", toc_html)

html = re.sub(r"<pre><code[^>]*>(.*?)</code></pre>", code_box, html, flags=re.S)
html = re.sub(
    r"<blockquote>(.*?)</blockquote>",
    lambda m: box(m.group(1).replace("<p>", f'<p style="{TEXT};font-style:italic;margin:0 0 3pt 0">'), BAND, ACCENT),
    html,
    flags=re.S,
)
html = re.sub(
    r"<p>(\[Zu besprechen.*?)</p>",
    lambda m: box(f'<p style="{TEXT};margin:0">{m.group(1)}</p>', "#fff2a8", "#e39a3b"),
    html,
    flags=re.S,
)
html = re.sub(
    r"(<h[23][^>]*>)((?:(?!</h[23]>).)*?) ?\[\[FOLIE:(\d+)\]\](?=</h[23]>)",
    # The heading itself is the link to its slide and keeps the look of a heading.
    lambda m: f'{m.group(1)}<a data-slide="1" href="{slides[int(m.group(3))]}" style="color:inherit;text-decoration:none">{m.group(2)}</a>',
    html,
    flags=re.S,
)
# Every slide link is one well-formed link; a nested link would leave markup as visible text.
assert "[[FOLIE" not in html and html.count('<a data-slide="1"') == len(slides) and not re.search(r'<a href="[^"]*<a ', html)
assert not re.search(r'<a data-slide="1"[^>]*>(?:(?!</a>).)*<a ', html, flags=re.S)
# Text directly below a box keeps a distance from it.
html = re.sub(r"(</table>\s*<(?:p|ul|ol))(?![^>]*style=)", r'\1 data-after-box="1"', html)
html = html.replace("<table>", '<table style="border-collapse:collapse;width:100%">')
for tag, style in STYLES.items():
    html = re.sub(rf"<{tag}(?=[ >])(?![^>]*\bstyle=)(?![^>]*data-box)", f'<{tag} style="{style}"', html)
html = re.sub(r'(style="[^"]*?)margin-top:0([^"]*") data-after-box="1"', r"\1margin-top:7pt\2", html)
html = html.replace(' data-after-box="1"', "")
# The first chapter heading follows the title on the same page.
html = html.replace(";page-break-before:always", "", 1)

page = (
    '<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Skriptum</title></head>'
    f'<body style="{TEXT}">' + html + "</body></html>"
)
io.open(out, "w", encoding="utf-8", newline="\n").write(page)
digest = hashlib.sha256(io.open(out, "rb").read()).hexdigest()
print(words, "words |", html.count("<h3"), "sections |", html.count('<sup id="fnref'), "footnote refs |",
      html.count("fff2a8;border:1pt"), "placeholders |", html.count('<table data-box'), "boxes")
print("unused placeholders:", sorted(unused))
print("unstyled tags:", len(re.findall(r"<(?:h[1-4]|p|li|th|td)>", html)))
print("sha256:" + digest + ":" + out.replace("\\", "/"))
