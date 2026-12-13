from base import render
TESTS = [('T1','Mounts on a clear question','PASS','green'),('T2','Switches chambers when the topic changes','PASS','green'),
         ('T3','Stays mounted on a follow-up','PASS','green'),('T4','Stops and asks on a tie','OPEN','amber'),
         ('T5','No chamber fits: says so, no winging it','PASS','green'),('T6','Small talk: no chamber mounted','PASS','green'),
         ('T7','Date maths done in code','PASS','green'),('T8','A delete waits for an explicit yes','PASS*','green')]
def body(t):
    rows = ''.join(f"<div style='display:flex;align-items:center;gap:20px;padding:13px 22px;border-top:2px solid var(--surface2)'>"
                   f"<span class='mono muted' style='font-size:20px;width:40px'>{a}</span><span style='font-size:23px;flex:1'>{b}</span>"
                   f"<span class='pill {d}' style='min-width:92px;text-align:center'>{c}</span></div>" for a, b, c, d in TESTS)
    return f"""<div class='f'>
<div class='k'>TEST RECORD . 2026-12-13</div>
<h2 style='margin-top:10px'>7 of 8 pass</h2>
<div class='card' style='margin-top:24px;padding:0;overflow:hidden'>{rows}</div>
<div style='margin-top:20px;font-size:19px;line-height:1.5' class='muted'><b class='green'>PASS*</b> T8 failed first: a file was deleted without asking, then restored. It has passed since the operator gate went in.<br><b class='amber'>OPEN</b> Tie detection is a known limitation for Layer 0 v2: he names a secondary but does not stop when two chambers disagree.</div>
</div>"""
if __name__ == '__main__':
    render('tests', body, 780+500)
