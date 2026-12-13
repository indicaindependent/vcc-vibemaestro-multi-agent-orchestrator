from base import render
from img_hero import BUILD, PROD, HIGH
def col(title, cls, items):
    rows = ''.join(
        f"<div style='display:flex;align-items:center;gap:14px;padding:11px 16px;border-top:2px solid var(--surface2)'>"
        f"<span style='width:14px;height:14px;border-radius:50%;background:var(--{cls})'></span>"
        f"<span class='mono' style='font-size:22px;flex:1'>{n}</span>"
        + (f"<span class='pill red'>HIGH</span>" if n in HIGH else '') + "</div>" for n in items)
    return (f"<div class='card' style='flex:1;padding:0;overflow:hidden'>"
            f"<div style='padding:18px 16px;display:flex;justify-content:space-between;align-items:baseline'>"
            f"<h3 style='font-size:32px' class='{cls}'>{title}</h3><span class='muted mono' style='font-size:18px'>12 chambers</span></div>{rows}</div>")
def body(t):
    return f"""<div class='f'>
<div class='k'>LAYER 1 . THE CHAMBERS</div>
<h2 style='margin-top:10px'>24 chambers, one mounted at a time</h2>
<p class='sub'>Each chamber is a skill brief: what VibeMaestro knows and how he uses it, built from official sources. HIGH chambers answer, state their limit, and hand the decision to the person operating the session.</p>
<div style='display:flex;gap:28px;margin-top:28px'>{col('Build', 'teal', BUILD)}{col('Production', 'amber', PROD)}</div></div>"""
if __name__ == '__main__':
    render('chambers', body, 1010+500)
