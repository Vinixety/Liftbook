#!/usr/bin/env python3
"""Bundle Liftbook into one self-contained HTML file: dist/Liftbook.html.

The single file runs by double-clicking it (no server), and is the same file
published as the Claude artifact. Run:  python3 build.py
"""
import base64
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent
html = (root / 'index.html').read_text()
css = (root / 'styles.css').read_text()
js = '\n'.join((root / f).read_text() for f in ('data.js', 'app.js')).replace('</script', '<\\/script')
icon = 'data:image/svg+xml;base64,' + base64.b64encode((root / 'icons' / 'icon.svg').read_bytes()).decode()

# Drop the install-only bits (manifest, home-screen icon); keep everything else.
html = re.sub(r'\s*<link rel="manifest"[^>]*>', '', html)
html = re.sub(r'\s*<link rel="apple-touch-icon"[^>]*>', '', html)
html = html.replace('href="icons/icon.svg"', f'href="{icon}"')
html = html.replace('<link rel="stylesheet" href="styles.css">', f'<style>\n{css}</style>')
html = html.replace('<script src="data.js"></script>\n<script src="app.js"></script>', f'<script>\n{js}\n</script>')
assert 'src="app.js"' not in html and '<style>' in html, 'build markers not found'

out = root / 'dist' / 'Liftbook.html'
out.parent.mkdir(exist_ok=True)
out.write_text(html)
print(f'Wrote {out} ({out.stat().st_size // 1024} KB)')
