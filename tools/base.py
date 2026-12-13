import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
T = {
 'dark': dict(bg='#0B1015', surface='#131A21', surface2='#1B242D', text='#F3F7F9', muted='#A9B6C2',
              teal='#2DD4E8', onteal='#0B1015', amber='#F5A524', red='#FF7A7A', green='#5EE3A1', border='#5C6B78'),
 'light': dict(bg='#F6F3EC', surface='#FFFFFF', surface2='#ECE7DC', text='#12171D', muted='#3D4751',
              teal='#0A5F6E', onteal='#FFFFFF', amber='#8A4B00', red='#B42318', green='#166534', border='#7A8590'),
}
def css(t):
    c = T[t]
    v = ';'.join(f'--{k}:{x}' for k, x in c.items())
    f = HERE + '/fonts/'
    return ("@font-face{font-family:'AHN';src:url('file://%satkinson.woff2') format('woff2');font-weight:400 700}"
            "@font-face{font-family:'FR';src:url('file://%sfraunces.woff2') format('woff2');font-weight:600 800}"
            "@font-face{font-family:'JB';src:url('file://%sjbmono.woff2') format('woff2');font-weight:400 600}" % (f, f, f)) + \
        ":root{%s}" % v + """
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--text);font-family:'AHN',sans-serif;width:1280px;overflow:hidden}
.f{padding:52px 60px;position:relative}
h1,h2,h3{font-family:'FR',Georgia,serif;font-weight:700;letter-spacing:-.01em}
h2{font-size:46px;line-height:1.1}
.k{font-family:'JB',monospace;font-size:17px;letter-spacing:.14em;color:var(--teal);font-weight:600}
.sub{font-size:24px;color:var(--muted);line-height:1.4;margin-top:12px;max-width:1100px}
.mono{font-family:'JB',monospace;white-space:nowrap}
.card{background:var(--surface);border:2px solid var(--border);border-radius:16px;padding:24px 26px}
.pill{display:inline-block;white-space:nowrap;font-family:'JB',monospace;font-weight:600;font-size:15px;padding:5px 12px;border-radius:999px;border:2px solid currentColor;letter-spacing:.06em}
.teal{color:var(--teal)} .amber{color:var(--amber)} .green{color:var(--green)} .red{color:var(--red)} .muted{color:var(--muted)}
"""
def page(t, body, h):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{css(t)}body{{height:{h}px}}</style></head><body>{body}</body></html>", h
def render(name, fn, h):
    out = HERE + '/out'; os.makedirs(out, exist_ok=True)
    for t in ('dark', 'light'):
        html, hh = page(t, fn(t), h)
        p = f'{out}/{name}-{t}.html'; open(p, 'w').write(html)
        png = f'{out}/{name}-{t}.png'
        subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--hide-scrollbars', '--disable-gpu',
                        f'--window-size=1280,{hh}', '--force-device-scale-factor=1', '--virtual-time-budget=3000',
                        f'--screenshot={png}', 'file://' + p], capture_output=True, timeout=90)
        from PIL import Image
        im = Image.open(png).convert('RGB'); W, H = im.size; bg = im.getpixel((2, H - 2)); px = im.load()
        y = H - 1
        while y > 0 and all(px[x, y] == bg for x in range(0, W, 4)): y -= 1
        im = im.crop((0, 0, W, min(H, y + 54)))
        im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(png, optimize=True)
        print(name, t, im.size[1], os.path.getsize(png))
