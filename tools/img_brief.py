from base import render
FM = [('id','the chamber id'),('title','its plain name'),('group','Build or Production'),('risk','HIGH on four chambers'),('researched','2026-12-12'),('due','researched + 30 days'),('sources','numbered, https only')]
BODY = [('Scope','what it answers and refuses'),('Current landscape','4-8 dated bullets, each cited'),('Working method','numbered steps'),('Stated limit','HIGH chambers only'),('Collision signal','words meaning another chamber fits'),('Maintenance','due date and early triggers')]
GATE = [('G1','Every bullet cites a listed source'),('G2','Every source is https, official, fetched that day'),('G3','Researched date is not in the future; due = +30 days'),('G4','A distinctive phrase from each source is found on the page')]
def body(t):
    fm = ''.join(f"<div style='display:flex;font-family:JB;font-size:19px;margin-top:6px'><span class='teal' style='width:150px'>{k}:</span><span>{v}</span></div>" for k, v in FM)
    bd = ''.join(f"<div style='margin-top:12px;font-size:20px'><b>{k}</b> <span class='muted'>. {v}</span></div>" for k, v in BODY)
    gt = ''.join(f"<div style='display:flex;gap:14px;align-items:center;margin-top:14px'><span class='pill green'>{k}</span><span style='font-size:20px'>{v}</span></div>" for k, v in GATE)
    return f"""<div class='f'>
<div class='k'>BRIEF ANATOMY . SMART TTL . THE GATE</div>
<h2 style='margin-top:10px'>A brief that fails the gate never mounts</h2>
<div style='display:flex;gap:28px;margin-top:28px'>
<div class='card' style='flex:1'><div class='k muted'>FRONT MATTER</div>{fm}<div style='height:2px;background:var(--surface2);margin:18px 0 6px'></div><div class='k muted'>BODY, IN THIS ORDER</div>{bd}</div>
<div style='flex:1;display:flex;flex-direction:column;gap:24px'>
<div class='card'><div class='k muted'>THE GATE</div>{gt}<div class='muted' style='font-size:18px;margin-top:16px'>First run: 24 of 24 passed, with deliberate-failure controls.</div></div>
<div class='card'><div class='k muted'>SMART TTL</div>
<div style='display:flex;align-items:center;margin-top:22px'>
<div style='text-align:center'><div class='mono teal' style='font-size:18px'>2026-12-12</div><div style='font-size:17px' class='muted'>researched</div></div>
<div style='flex:1;height:10px;background:var(--teal);margin:0 14px;border-radius:5px'></div>
<div style='text-align:center'><div class='mono amber' style='font-size:18px'>2027-01-11</div><div style='font-size:17px' class='muted'>due</div></div>
<div style='width:70px;height:10px;margin:0 14px;border-radius:5px;background:repeating-linear-gradient(90deg,var(--red) 0 10px,transparent 10px 18px)'></div>
<span class='pill red'>STALE</span></div>
<div style='font-size:19px;margin-top:18px'>Past due, the chamber does not fire. VibeMaestro says it is stale instead of answering from it.</div></div>
</div></div></div>"""
if __name__ == '__main__':
    render('brief', body, 800+500)
