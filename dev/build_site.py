# Wraps the artifact version of Term Worm into a full standalone page for GitHub Pages.
# Usage: python build_site.py <artifact html> <output index.html> "<description>"
import sys
src = open(sys.argv[1], encoding='utf8').read()
desc = sys.argv[3]
cut = src.index('</style>') + len('</style>')
headpart = src[:cut].replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
body = src[cut:].lstrip('\n')
icon = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
        "%3Ccircle cx='12' cy='40' r='9' fill='%23E7839A'/%3E%3Ccircle cx='24' cy='38' r='9' fill='%23E7839A'/%3E"
        "%3Ccircle cx='36' cy='40' r='9' fill='%23E7839A'/%3E%3Ccircle cx='48' cy='34' r='12' fill='%23E7839A'/%3E"
        "%3Ccircle cx='46' cy='30' r='2.5' fill='%231B2A22'/%3E%3Ccircle cx='53' cy='31' r='2.5' fill='%231B2A22'/%3E%3C/svg%3E")
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{desc}">
<meta property="og:title" content="Term Worm">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://pkj2930.github.io/term-worm/">
<link rel="canonical" href="https://pkj2930.github.io/term-worm/">
<link rel="icon" href="{icon}">
<style>
:root {{ color-scheme: light; padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }}
body {{ margin: 0; font: 14px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; }}
img {{ max-width: 100%; }}
[hidden] {{ display: none !important; }}
</style>
{headpart}
</head>
<body>
{body}
</body>
</html>
'''
open(sys.argv[2], 'w', encoding='utf8', newline='\n').write(html)
print('built', sys.argv[2])
