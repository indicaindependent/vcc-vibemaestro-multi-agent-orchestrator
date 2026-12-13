import math
from base import render, T
BUILD = ['debugging','sign-in-access','data-databases','apis-integrations','deploy-hosting-domains','security-secrets','cost-credits','performance','accessibility','ui-design-systems','testing','ai-models-in-apps']
PROD = ['prompt-writing','prompt-testing','image-prompting','video-prompting','music-prompting','motion-titles-captions','workflows-automation','versions-backups','ship-checks','rights-licensing','money-release','voice-likeness-consent']
HIGH = {'security-secrets','rights-licensing','money-release','voice-likeness-consent'}
def cylinder(t, size=400):
    c = T[t]; cx = cy = size/2; R = size*0.40; r = size*0.045
    s = f"<svg width='{size}' height='{size}' viewBox='0 0 {size} {size}' xmlns='http://www.w3.org/2000/svg'>"
    s += f"<circle cx='{cx}' cy='{cy}' r='{R+r+16}' fill='{c['surface']}' stroke='{c['border']}' stroke-width='3'/>"
    for i, name in enumerate(BUILD + PROD):
        a = -math.pi/2 + i * 2*math.pi/24
        x, y = cx + R*math.cos(a), cy + R*math.sin(a)
        col = c['teal'] if i < 12 else c['amber']
        s += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{col}'/>"
        if name in HIGH:
            s += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r+6:.1f}' fill='none' stroke='{c['red']}' stroke-width='3'/>"
    s += f"<circle cx='{cx}' cy='{cy}' r='{size*0.2}' fill='{c['bg']}' stroke='{c['teal']}' stroke-width='4'/>"
    s += f"<text x='{cx}' y='{cy-6}' text-anchor='middle' font-family='JB' font-weight='600' font-size='22' fill='{c['text']}' letter-spacing='3'>LAYER 0</text>"
    s += f"<text x='{cx}' y='{cy+26}' text-anchor='middle' font-family='FR' font-weight='700' font-size='26' fill='{c['teal']}'>the hand</text>"
    return s + "</svg>"
def body(t):
    return f"""<div class='f' style='display:flex;gap:40px;align-items:center;height:560px'>
<div style='flex:1'>
<div class='k'>VCC . BUILDER'S COMPANION AGENT</div>
<h1 style='font-size:96px;line-height:1;margin-top:18px'>VibeMaestro</h1>
<p style='font-size:30px;line-height:1.35;margin-top:22px'>A multi-agent orchestrator that helps VCC cohorts build, fix, ship and protect their apps and media.</p>
<div style='margin-top:30px;display:flex;flex-wrap:wrap;gap:12px'>
<span class='pill teal'>24 CHAMBERS</span><span class='pill amber'>ONE AT A TIME</span><span class='pill green'>LAYER 0 INSTALLED</span></div>
<p class='muted' style='font-size:20px;margin-top:22px'><span class='teal'>&#9679;</span> 12 Build &nbsp; <span class='amber'>&#9679;</span> 12 Production &nbsp; <span class='red'>&#9675;</span> HIGH risk</p>
</div>
<div>{cylinder(t)}</div></div>"""
if __name__ == '__main__':
    render('hero', body, 560+500)
