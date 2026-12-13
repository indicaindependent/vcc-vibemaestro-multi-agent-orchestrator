from base import render
def bar(w, c='surface2'):
    return f"<div style='height:16px;width:{w}%;background:var(--{c});border-radius:8px;margin-top:12px'></div>"
def note(n, c, title, text):
    return (f"<div style='display:flex;gap:16px;margin-bottom:22px'><div style='flex:none;width:44px;height:44px;border-radius:50%;"
            f"background:var(--{c});color:var(--bg);font-family:JB;font-weight:600;font-size:22px;display:flex;align-items:center;justify-content:center'>{n}</div>"
            f"<div><div style='font-size:24px;font-weight:700'>{title}</div><div class='muted' style='font-size:19px;line-height:1.4;margin-top:4px'>{text}</div></div></div>")
def mark(n, c):
    return (f"<span style='display:inline-flex;width:30px;height:30px;border-radius:50%;background:var(--{c});color:var(--bg);"
            f"font-family:JB;font-weight:600;font-size:16px;align-items:center;justify-content:center;margin-right:12px;flex:none'>{n}</span>")
def body(t):
    chip = "display:inline-block;font-family:JB;font-size:17px;padding:6px 12px;border-radius:8px;background:var(--surface2);margin-right:10px"
    return f"""<div class='f'>
<div class='k'>A CHAMBER ANSWER, ANNOTATED</div>
<h2 style='margin-top:10px'>Mounting you can check from the transcript alone</h2>
<div style='display:flex;gap:36px;margin-top:28px'>
<div class='card' style='flex:1.25'>
<div style='display:flex;align-items:flex-start'>{mark(1,'teal')}<div class='mono' style='white-space:normal;font-size:19px;line-height:1.45;color:var(--teal);font-weight:600'>Mounting Chamber 02: Sign-in and access. Brief due 2027-01-11, fresh (checked in code). Secondary: 01 Debugging.</div></div>
<div style='margin-top:18px;display:flex;align-items:center'>{mark(2,'amber')}<span style='{chip}'>$ date -u</span><span style='{chip}'>read brief: sign-in-access</span></div>
<div style='margin-top:14px;display:flex'>{mark(3,'green')}<div style='flex:1'>{bar(96)}{bar(88)}{bar(92)}{bar(64)}</div></div>
<div style='margin-top:22px;display:flex;align-items:flex-start'>{mark(4,'teal')}<div style='font-size:19px;line-height:1.5'><b>Chamber: Sign-in and access, brief checked 2026-12-12</b><br><span class='muted'>Sources:</span><div style='display:flex;gap:10px;margin-top:8px'>{''.join("<span style='height:14px;width:150px;border-radius:7px;background:var(--teal);opacity:.55'></span>" for _ in range(3))}</div></div></div>
</div>
<div style='flex:1'>
{note(1,'teal','Mount line comes first','Before any substance. An announcement made afterwards describes, it does not commit.')}
{note(2,'amber','Clock and brief before writing','The live clock, then the one best brief. An answer written without that read is invalid.')}
{note(3,'green','One chamber, never a blend','The secondary is named aloud, but the answer stays inside the primary.')}
{note(4,'teal','Proof line and sources','Ends with the chamber, the brief date and clickable official sources.')}
</div></div></div>"""
if __name__ == '__main__':
    render('answer', body, 690+500)
