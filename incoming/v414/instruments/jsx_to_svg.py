"""A drawing's widget source, one line of JSX, as a standalone SVG file.

    python3 jsx_to_svg.py WIDGET_CODE.txt OUT.svg

The widget source is what the drawing makers in this folder write. Colours are the
drawing tokens' light values; the helpers (chip, cell, sq, arm) are drawn as rects.
"""
import re
import sys
import xml.etree.ElementTree as ET

COLOURS = {
    'ink': '#202124', 'quiet': '#5f6368', 'edge': '#9aa0a6', 'rule': '#dadce0',
    'tint': '#eeeeec', 'odd': '#2f74d0', 'even': '#e5652e', 'now': '#2f74d0', 'nxt': '#e5652e',
}
KEBAB = {'fontSize': 'font-size', 'fontWeight': 'font-weight', 'textAnchor': 'text-anchor',
         'strokeWidth': 'stroke-width', 'fillOpacity': 'fill-opacity', 'strokeDasharray': 'stroke-dasharray'}


def colour(name):
    name = name.strip().strip("'")
    return COLOURS.get(name, name)


def rect(x, y, w, h, fill, opacity, stroke, sw, rx=None):
    r = f" rx='{rx}'" if rx is not None else ''
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}'{r} fill='{fill}' fill-opacity='{opacity}' "
            f"stroke='{stroke}' stroke-width='{sw}'/>")


def helper(m):
    name, args = m.group(1), [a.strip() for a in m.group(2).split(',')]
    if name == 'chip':
        x, y, col, prime = args
        c = colour(col); p = prime == 'true'
        return rect(x, y, 20, 20, c if p else 'none', 0.2 if p else 0, c, 1.5, 4)
    if name == 'cell' and len(args) == 4:
        x, y, col, p = args
        c = colour(col); p = p == '1'
        return rect(x, y, 40, 18, c if p else 'none', 0.2 if p else 0, c, 1.25, 4)
    if name == 'cell' and len(args) == 6:
        x, y, f, s, o, d = args
        return rect(x, y, 20, 20, colour(f), o, colour(s), 2.5 if d == '1' else 1.25, 4)
    if name == 'sq':
        x, y, s = args
        return rect(x, y, s, s, colour('odd'), 0.25, colour('odd'), 1.5)
    if name == 'arm':
        x, y, a, b = args
        return rect(x, y, a, b, colour('even'), 0.2, colour('even'), 1.5)
    raise ValueError(f'unknown helper {name}')


def convert(code):
    body = code[code.index('return <svg') + len('return '):code.rindex('</svg>') + len('</svg>')]
    body = re.sub(r"\{(chip|cell|sq|arm)\(([^()]*)\)\}", helper, body)
    body = re.sub(r"aria-label=\{`([^`]*)`\}", lambda m: "aria-label='" + m.group(1).replace('&', '&amp;').replace("'", '’') + "'", body)
    body = re.sub(r" data-claude-(?:text-id|anchor)='[^']*'", '', body)
    body = re.sub(r"=\{([A-Za-z]+)\}", lambda m: "='" + colour(m.group(1)) + "'", body)
    body = re.sub(r"=\{([0-9.]+)\}", lambda m: "='" + m.group(1) + "'", body)
    for k, v in KEBAB.items():
        body = body.replace(f' {k}=', f' {v}=')
    vb = re.search(r"viewBox='0 0 (\d+) (\d+)'", body)
    w, h = vb.group(1), vb.group(2)
    body = body.replace('<svg ', f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' "
                        "font-family='Inter, Helvetica, Arial, sans-serif' ", 1)
    first = body.index('>') + 1
    body = body[:first] + f"<rect x='0' y='0' width='{w}' height='{h}' fill='#ffffff'/>" + body[first:]
    assert '{' not in body and '}' not in body, body[body.find('{') - 40:body.find('{') + 40]
    ET.fromstring(body)
    return body + '\n'


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    open(out, 'w').write(convert(open(src).read()))
    print(out)
