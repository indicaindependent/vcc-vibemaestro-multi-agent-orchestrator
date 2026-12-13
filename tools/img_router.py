from base import render
STEPS = [('teal','1','Read the clock','date -u, in code'),('teal','2','Match the index','plain words a beginner types'),
         ('amber','3','Tie or no match?','STOP: one question','stop'),('teal','4','Read ONE brief','the best match only'),
         ('amber','5','Past due?','STOP: say it is stale','stop'),('green','6','Announce the mount','first line, every time'),
         ('green','7','Answer inside it','one chamber, no blend'),('green','8','Proof line and log','chamber, date, sources')]
def box(c, n, title, sub, stop=None):
    bd = f"3px dashed var(--{c})" if stop else f"3px solid var(--{c})"
    return (f"<div style='width:262px;height:150px;border:{bd};border-radius:16px;background:var(--surface);padding:16px 18px'>"
            f"<div class='mono {c}' style='font-size:18px;font-weight:600'>{n}</div><div style='font-size:25px;font-weight:700;margin-top:4px'>{title}</div>"
            f"<div class='muted' style='font-size:18px;margin-top:6px'>{sub}</div></div>")
def arrow():
    return "<div style='width:32px;text-align:center;font-size:30px;color:var(--muted);align-self:center'>&#8594;</div>"
def row(items):
    out = ''
    for i, s in enumerate(items):
        out += box(*s) + (arrow() if i < len(items) - 1 else '')
    return f"<div style='display:flex;justify-content:center'>{out}</div>"
def body(t):
    return f"""<div class='f'>
<div class='k'>THE ROUTER . EVERY MESSAGE</div>
<h2 style='margin-top:10px'>Choosing comes before writing</h2>
<p class='sub'>Re-run on every new message. If the winner changes, the answer opens with <span class='mono'>Unmounting Chamber X. Mounting Chamber Y</span>.</p>
<div style='margin-top:30px'>{row(STEPS[:4])}</div>
<div style='text-align:right;font-size:30px;color:var(--muted);margin:6px 120px'>&#8595;</div>
<div>{row(STEPS[4:])}</div>
<div style='margin-top:22px;display:flex;gap:24px;font-size:19px' class='muted'><span><span class='amber'>- - -</span> dashed: a mandatory stop</span><span>No chamber fits: <span class='mono'>No chamber mounted.</span> It never answers as the expert itself.</span></div>
</div>"""
if __name__ == '__main__':
    render('router', body, 720+500)
