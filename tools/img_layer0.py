from base import render
JOBS = [
 ('teal', 'JOB 1', 'Time authority', ['Reads the live clock with <span class=mono>date -u</span> before any date-dependent answer.', 'Does date maths in code, never in its head.', 'If the clock call fails, says so and marks dates UNVERIFIED.']),
 ('amber', 'JOB 2', 'Router operator', ['Re-scores every new message, not once per chat.', 'Announces the mount first, and the unmount when the topic changes.', 'One chamber per answer. Never a blend.']),
 ('green', 'JOB 3', 'Delegation', ['Every task gets an owner before it gets effort.', 'SELF, OPERATOR, SAFETY PATH, ELSEWHERE, DOCTRINE, TRIAGE.', 'Unsure means TRIAGE: stop and ask one question.']),
]
def card(c, k, title, lines):
    li = ''.join(f"<li style='margin-top:12px'>{x}</li>" for x in lines)
    return (f"<div class='card' style='flex:1;border-top:8px solid var(--{c})'><div class='k {c}'>{k}</div>"
            f"<h3 style='font-size:34px;margin-top:8px'>{title}</h3><ul style='font-size:21px;line-height:1.4;padding-left:22px;margin-top:6px'>{li}</ul></div>")
def body(t):
    return f"""<div class='f'>
<div class='k'>LAYER 0 . THE HAND</div>
<h2 style='margin-top:10px'>The hand on the gun, never the round in it</h2>
<p class='sub'>Layer 0 holds no domain knowledge. It checks the clock, decides which chamber fires, and decides who owns the task.</p>
<div style='display:flex;gap:24px;margin-top:28px'>{''.join(card(*j) for j in JOBS)}</div>
<div class='card' style='margin-top:24px;display:flex;align-items:center;gap:20px;border-color:var(--amber)'>
<span class='pill amber'>OPERATOR GATE</span><span style='font-size:23px'>No delete, overwrite, publish or spend without a later, explicit yes from the person operating the session.</span></div>
</div>"""
if __name__ == '__main__':
    render('layer0', body, 720+500)
