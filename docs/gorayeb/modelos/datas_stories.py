"""Stories das datas comemorativas (resto de 2026 e 2027), um layout por data.

    python3 -I docs/gorayeb/modelos/datas_stories.py
    node docs/gorayeb/modelos/foto.cjs $PWD/docs/gorayeb/modelos/datas-comemorativas-stories.html "<ids>" <pasta>

Pedido do Victor em 15/12/2026: só stories (1080x1920), sem legenda, uma arte
diferente da outra. Lista de 2027 em linha-editorial/datas_2027.py.
"""
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
G = AQUI.parent.as_uri()
IMG = G + "/img/datas/"
EQ = G + "/img/equipe/"
LOGO_C = G + "/assets/logo-horizontal-claro.png"
LOGO_E = G + "/assets/logo-horizontal-escuro.png"

VERDE, OURO, CREME, BORDO, MARROM, TINTA = "#12160f", "#b8943d", "#ebe3c8", "#63260f", "#6c4d2e", "#1b2316"

# ---------------------------------------------------------------- desenhos
def svg_estrela():
    raios = "".join(f'<line x1="0" y1="-70" x2="0" y2="-250" transform="rotate({a})"/>' for a in range(0, 360, 15))
    return f'''<svg viewBox="-300 -300 600 600" width="760" height="760"><g stroke="{OURO}" stroke-width="2" opacity=".55">{raios}</g>
<path d="M0,-150 L26,-26 L150,0 L26,26 L0,150 L-26,26 L-150,0 L-26,-26Z" fill="{OURO}"/>
<circle r="18" fill="{VERDE}"/><circle r="268" fill="none" stroke="{OURO}" stroke-width="2"/></svg>'''

def svg_bolas():
    out = []
    for x, y, r, c in [(-180, 40, 54, OURO), (0, 120, 74, BORDO), (170, 20, 46, CREME)]:
        out.append(f'<line x1="{x}" y1="-260" x2="{x}" y2="{y-r}" stroke="{OURO}" stroke-width="3"/>'
                   f'<rect x="{x-14}" y="{y-r-18}" width="28" height="20" rx="3" fill="{OURO}"/>'
                   f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
                   f'<path d="M{x-r*.6},{y-r*.2} Q{x},{y-r*.6} {x+r*.6},{y-r*.2}" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="4"/>')
    return f'<svg viewBox="-280 -260 560 420" width="760" height="570">{"".join(out)}</svg>'

def svg_chapeu_gancho():
    return f'''<svg viewBox="0 0 600 600" width="640" height="640">
<line x1="300" y1="40" x2="300" y2="120" stroke="{TINTA}" stroke-width="10" stroke-linecap="round"/>
<path d="M300 120 q0 30 -26 34" fill="none" stroke="{TINTA}" stroke-width="10" stroke-linecap="round"/>
<ellipse cx="300" cy="330" rx="250" ry="62" fill="{MARROM}"/>
<path d="M180 330 C180 170 230 150 300 150 C370 150 420 170 420 330Z" fill="{OURO}"/>
<path d="M182 290 C230 306 370 306 418 290 L420 322 C370 340 230 340 180 322Z" fill="{BORDO}"/>
<ellipse cx="300" cy="330" rx="250" ry="62" fill="none" stroke="{TINTA}" stroke-width="3" opacity=".25"/></svg>'''

def svg_dois_chapeus():
    def chapeu(cx, cy, s, cor, faixa):
        return (f'<g transform="translate({cx} {cy}) scale({s})"><ellipse cx="0" cy="0" rx="200" ry="50" fill="{cor}"/>'
                f'<path d="M-96 0 C-96 -130 -56 -150 0 -150 C56 -150 96 -130 96 0Z" fill="{cor}"/>'
                f'<path d="M-95 -34 C-56 -20 56 -20 95 -34 L96 -6 C56 8 -56 8 -96 -6Z" fill="{faixa}"/></g>')
    return f'<svg viewBox="0 0 760 420" width="820" height="453">{chapeu(270, 330, 1.25, OURO, BORDO)}{chapeu(590, 360, .72, CREME, OURO)}</svg>'

def svg_pino_cafe():
    folhas = "".join(f'<path d="M0 0 C30 -40 90 -40 120 0 C90 40 30 40 0 0Z" fill="{c}" transform="translate({x} {y}) rotate({r})"/>'
                     for x, y, r, c in [(120, 330, -30, "#46603a"), (330, 380, 200, "#46603a"), (150, 470, 20, "#3a5230"), (300, 260, 150, "#3a5230")])
    graos = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{BORDO}"/><circle cx="{x-6}" cy="{y-7}" r="6" fill="#a2452a"/>'
                    for x, y in [(230, 330), (262, 360), (222, 375), (258, 400), (235, 300)])
    return f'''<svg viewBox="0 0 460 620" width="470" height="633">
<path d="M230 40 C120 40 60 120 60 210 C60 330 230 520 230 520 C230 520 400 330 400 210 C400 120 340 40 230 40Z" fill="{OURO}"/>
<circle cx="230" cy="205" r="66" fill="{VERDE}"/>
<line x1="80" y1="560" x2="380" y2="560" stroke="{OURO}" stroke-width="3"/></svg>''', f'<svg viewBox="40 220 380 300" width="520" height="410"><line x1="60" y1="420" x2="420" y2="300" stroke="#5a3d22" stroke-width="10" stroke-linecap="round"/>{folhas}{graos}</svg>'

def svg_calculadora():
    teclas = "".join(f'<rect x="{70+c*100}" y="{300+r*90}" width="80" height="70" rx="12" fill="{CREME if (r, c) != (3, 3) else OURO}"/>' for r in range(4) for c in range(4))
    return f'''<svg viewBox="0 0 600 720" width="560" height="672">
<rect x="380" y="60" width="200" height="600" rx="16" fill="{BORDO}"/><rect x="400" y="60" width="16" height="600" fill="#4a1c0b"/>
<g stroke="{CREME}" stroke-width="3" opacity=".6">{"".join(f'<line x1="440" y1="{140+i*50}" x2="550" y2="{140+i*50}"/>' for i in range(10))}</g>
<rect x="40" y="120" width="440" height="580" rx="34" fill="{TINTA}"/>
<rect x="70" y="160" width="380" height="110" rx="14" fill="#2e3a24"/>
<text x="430" y="240" text-anchor="end" font-family="HN" font-weight="300" font-size="64" fill="{OURO}">1.000.000</text>{teclas}</svg>'''

def svg_barras():
    bs = "".join(f'<rect x="{40+i*150}" y="{560-h}" width="110" height="{h}" rx="6" fill="{c}"/>'
                 for i, (h, c) in enumerate([(90, CREME), (170, CREME), (270, OURO), (400, OURO)]))
    return f'''<svg viewBox="0 0 640 640" width="680" height="680">{bs}
<path d="M95 440 C220 420 360 330 600 120" fill="none" stroke="{BORDO}" stroke-width="8" stroke-linecap="round"/>
<path d="M600 120 l-46 6 M600 120 l-8 46" stroke="{BORDO}" stroke-width="8" stroke-linecap="round"/>
<line x1="20" y1="562" x2="620" y2="562" stroke="{CREME}" stroke-width="3"/></svg>'''

def svg_estrelas():
    def est(x, y, r):
        import math
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * .42
            pts.append(f"{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{OURO}"/>'
    pos = [(120, 90, 30), (260, 60, 18), (400, 110, 26), (540, 70, 16), (650, 130, 22), (200, 190, 14), (480, 200, 12), (330, 160, 10), (600, 230, 10), (80, 230, 12)]
    return f'<svg viewBox="0 0 760 280" width="900" height="332">{"".join(est(*p) for p in pos)}</svg>'

def svg_arvore():
    camadas = []
    for i, (w, y) in enumerate([(160, 120), (240, 230), (320, 350), (400, 480)]):
        camadas.append(f'<path d="M300 {y-150} L{300+w/2} {y} L{300-w/2} {y}Z" fill="{["#2f4a2a", "#355432", "#3b5d38", "#41663e"][i]}"/>')
    enfeites = "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}"/>' for x, y, c in [(270, 190, OURO), (340, 300, BORDO), (240, 330, OURO), (380, 430, OURO), (300, 400, CREME), (210, 450, BORDO), (330, 220, CREME)])
    return f'''<svg viewBox="0 0 600 620" width="780" height="806">{"".join(camadas)}{enfeites}
<rect x="275" y="480" width="50" height="70" fill="{MARROM}"/>
<path d="M300,-10 L312,22 L346,22 L318,42 L328,74 L300,54 L272,74 L282,42 L254,22 L288,22Z" fill="{OURO}" transform="translate(0 0)"/>
<line x1="120" y1="552" x2="480" y2="552" stroke="{TINTA}" stroke-width="3"/></svg>'''

def svg_fogos():
    import math, random
    rnd = random.Random(7)
    out = []
    for cx, cy, r, n, cor in [(300, 300, 230, 28, OURO), (760, 210, 170, 22, CREME), (820, 560, 120, 18, OURO), (130, 640, 100, 16, CREME)]:
        for i in range(n):
            a = 2 * math.pi * i / n + rnd.uniform(-.05, .05)
            r0, r1 = r * .28, r * rnd.uniform(.8, 1)
            x0, y0, x1, y1 = cx + r0*math.cos(a), cy + r0*math.sin(a), cx + r1*math.cos(a), cy + r1*math.sin(a)
            out.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{cor}" stroke-width="5" stroke-linecap="round"/>')
            out.append(f'<circle cx="{cx + (r1+16)*math.cos(a):.0f}" cy="{cy + (r1+16)*math.sin(a):.0f}" r="6" fill="{cor}"/>')
    pts = "".join(f'<circle cx="{rnd.randint(20, 1040)}" cy="{rnd.randint(20, 860)}" r="{rnd.choice([2, 3, 4])}" fill="{CREME}" opacity="{rnd.uniform(.3, .8):.2f}"/>' for _ in range(70))
    return f'<svg viewBox="0 0 1080 880" width="1080" height="880">{pts}{"".join(out)}</svg>'

def svg_sol():
    raios = "".join(f'<rect x="-6" y="-470" width="12" height="150" rx="6" fill="{OURO}" transform="rotate({a})" opacity="{.9 if a % 30 == 0 else .45}"/>' for a in range(-90, 91, 15))
    return f'<svg viewBox="-520 -500 1040 520" width="1000" height="500"><g>{raios}</g><circle r="280" fill="{OURO}"/><rect x="-520" y="0" width="1040" height="30" fill="{VERDE}"/></svg>'

# ---------------------------------------------------------------- desenhos da rodada 2 (comentários de 15/12)
def svg_bandeira_araguari(w=880):
    # Bandeira de Araguari pela descrição do FOTW (fonte: site oficial do município):
    # azul com cruz e aspas vermelhas filetadas de branco, retângulo branco ao centro
    # com o brasão e quatro periquitos verdes voando para a direita.
    AZ, VM = "#0b1f8c", "#d8191f"
    per = lambda x, y, s=1: (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C18 -10 40 -12 58 -6 L96 -20 L66 2 C50 10 22 12 0 0Z" fill="#2e7d32"/>'
                             f'<path d="M20 -6 L44 -26 L40 -4Z" fill="#1b5e20"/><circle cx="56" cy="-6" r="3" fill="{CREME}"/></g>')
    bras = (f'<g transform="translate(450 300)"><path d="M-52 -64 L52 -64 L52 10 C52 50 0 70 0 70 C0 70 -52 50 -52 10Z" fill="#c8662b" stroke="#7a3b1c" stroke-width="5"/>'
            f'<path d="M-52 22 L52 22" stroke="#1f4fa0" stroke-width="16"/><path d="M-22 -40 L22 -40 L22 8 L-22 8Z" fill="#a33a1c"/>'
            f'<path d="M-60 -70 L-48 -96 L-30 -78 L-14 -100 L0 -80 L14 -100 L30 -78 L48 -96 L60 -70Z" fill="#9aa1a5"/>'
            f'<path d="M-70 -10 C-86 30 -60 74 -12 84" fill="none" stroke="#2e7d32" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M70 -10 C86 30 60 74 12 84" fill="none" stroke="#2e7d32" stroke-width="10" stroke-linecap="round"/></g>')
    cruz = (f'<path d="M0 0 L900 600 M900 0 L0 600" stroke="#fff" stroke-width="70"/><path d="M0 0 L900 600 M900 0 L0 600" stroke="{VM}" stroke-width="26"/>'
            f'<path d="M450 0 V600 M0 300 H900" stroke="#fff" stroke-width="90"/><path d="M450 0 V600 M0 300 H900" stroke="{VM}" stroke-width="40"/>')
    return (f'<svg viewBox="0 0 900 600" width="{w}" height="{w*2//3}" style="box-shadow:0 18px 50px rgba(0,0,0,.35)"><rect width="900" height="600" fill="{AZ}"/>{cruz}'
            f'<rect x="250" y="170" width="400" height="260" fill="#fff"/>{per(280,200,.9)}{per(530,200,.9)}{per(280,415,.9)}{per(530,415,.9)}{bras}</svg>')

def svg_bando_periquitos():
    import random
    rnd = random.Random(3)
    def ave(x, y, s, r, c1, c2):
        return (f'<g transform="translate({x} {y}) rotate({r:.0f}) scale({s:.2f})">'
                f'<path d="M-60 6 L-170 40 L-150 22 L-175 24 L-58 -4Z" fill="{c2}"/>'
                f'<ellipse cx="0" cy="0" rx="62" ry="30" fill="{c1}"/>'
                f'<path d="M10 4 C0 26 -30 30 -44 22 C-24 16 -8 10 10 4Z" fill="#d9d36a"/>'
                f'<circle cx="58" cy="-14" r="28" fill="{c1}"/>'
                f'<path d="M80 -20 C98 -18 100 -4 88 2 C86 -6 82 -10 76 -10Z" fill="#f0e2b0"/>'
                f'<circle cx="64" cy="-20" r="5.5" fill="{TINTA}"/><circle cx="65.5" cy="-21.5" r="1.8" fill="#fff"/>'
                f'<path d="M-10 -14 C-30 -70 -80 -100 -120 -104 C-90 -70 -60 -40 -40 -10Z" fill="{c2}"/>'
                f'<path d="M-24 -30 C-50 -62 -84 -82 -110 -88" fill="none" stroke="{c1}" stroke-width="4" opacity=".7"/></g>')
    pos = [(170, 120, .95, -8), (420, 70, .75, -14), (640, 150, 1.05, -4), (880, 80, .8, -12), (330, 230, .7, -2), (790, 250, .65, -10)]
    cores = [("#3fa34d", "#2a7a35"), ("#52b45a", "#2e7d32"), ("#3a9a44", "#226b2c")]
    return f'<svg viewBox="0 0 1080 320" width="1080" height="320">{"".join(ave(x, y, s, r, *cores[i % 3]) for i, (x, y, s, r) in enumerate(pos))}</svg>'

def svg_perfil_solo():
    import random
    rnd = random.Random(5)
    camadas = [(0, 70, "#3b2a1a"), (70, 260, "#6b3a1f"), (260, 470, "#9a4a24"), (470, 760, "#c27a45")]
    out = [f'<rect x="0" y="{a}" width="1080" height="{b-a}" fill="{c}"/>' for a, b, c in camadas]
    for a, b, c in camadas[1:]:
        pts = " ".join(f"{x},{a + rnd.randint(-14, 14)}" for x in range(0, 1081, 60))
        out.append(f'<polyline points="{pts}" fill="none" stroke="rgba(0,0,0,.18)" stroke-width="6"/>')
    out += [f'<ellipse cx="{rnd.randint(40, 1040)}" cy="{rnd.randint(300, 740)}" rx="{rnd.randint(14, 40)}" ry="{rnd.randint(10, 26)}" fill="rgba(235,227,200,.{rnd.randint(15, 35)})"/>' for _ in range(26)]
    raiz = lambda x: (f'<path d="M{x} 70 C{x-20} 160 {x+30} 220 {x-10} 330 M{x-6} 150 C{x-60} 190 {x-90} 230 {x-120} 300 M{x+6} 200 C{x+50} 240 {x+80} 300 {x+90} 380" '
                      f'fill="none" stroke="#e8d9a8" stroke-width="5" stroke-linecap="round" opacity=".8"/>')
    broto = lambda x, h: (f'<path d="M{x} 70 V{70-h}" stroke="#4f8a3a" stroke-width="10" stroke-linecap="round"/>'
                          f'<path d="M{x} {70-h+30} C{x-70} {70-h-10} {x-90} {70-h+40} {x-10} {70-h+60}Z" fill="#5fa046"/>'
                          f'<path d="M{x} {70-h+10} C{x+80} {70-h-40} {x+100} {70-h+20} {x+8} {70-h+40}Z" fill="#6fb552"/>')
    out += [raiz(300), raiz(760), broto(300, 170), broto(760, 120)]
    rotulos = [("Camada fértil", 160), ("Subsolo", 365), ("Rocha alterada", 615)]
    out += [f'<text x="1040" y="{y}" text-anchor="end" font-family="HN" font-size="30" font-weight="400" fill="{CREME}" opacity=".85">{t}</text>' for t, y in rotulos]
    return f'<svg viewBox="0 -140 1080 900" width="1080" height="900">{"".join(out)}</svg>'

def svg_estetoscopio():
    return (f'<svg viewBox="0 0 900 900" width="900" height="900">'
            f'<path d="M190 120 C120 240 110 620 300 760 C420 850 560 830 640 760" fill="none" stroke="{OURO}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M710 120 C780 240 790 520 700 640" fill="none" stroke="{OURO}" stroke-width="18" stroke-linecap="round"/>'
            f'<circle cx="190" cy="112" r="20" fill="{CREME}"/><circle cx="710" cy="112" r="20" fill="{CREME}"/>'
            f'<path d="M640 760 C700 720 720 690 700 640" fill="none" stroke="{OURO}" stroke-width="18" stroke-linecap="round"/>'
            f'<circle cx="700" cy="610" r="52" fill="{CREME}" stroke="{OURO}" stroke-width="12"/><circle cx="700" cy="610" r="24" fill="#9aa1a5"/></svg>')

def svg_armazem():
    toldo = "".join(f'<path d="M{120+i*70} 300 h70 v40 a35 35 0 0 1 -70 0Z" fill="{OURO if i % 2 == 0 else CREME}"/>' for i in range(10))
    return (f'<svg viewBox="0 0 960 760" width="960" height="760">'
            f'<rect x="120" y="160" width="700" height="140" fill="{BORDO}"/><text x="470" y="255" text-anchor="middle" font-family="HN" font-weight="700" font-size="64" fill="{CREME}" letter-spacing="6">ARMAZÉM</text>'
            f'<rect x="140" y="340" width="660" height="380" fill="{CREME}"/>{toldo}'
            f'<rect x="200" y="420" width="220" height="180" fill="#2a3a28"/><rect x="200" y="420" width="220" height="180" fill="none" stroke="{MARROM}" stroke-width="14"/>'
            f'<path d="M310 420 V600 M200 510 H420" stroke="{MARROM}" stroke-width="10"/>'
            f'<rect x="510" y="440" width="190" height="280" fill="{MARROM}"/><circle cx="676" cy="590" r="10" fill="{OURO}"/>'
            f'<rect x="90" y="720" width="760" height="20" fill="{TINTA}"/>'
            f'<path d="M860 720 V420" stroke="#4f8a3a" stroke-width="12"/><circle cx="860" cy="380" r="80" fill="#5fa046"/><circle cx="820" cy="430" r="50" fill="#4f8a3a"/></svg>')

def svg_curvas_terra():
    linhas = "".join(f'<path d="M-40 {120+i*58} C240 {60+i*58} 520 {200+i*58} 1120 {100+i*58}" fill="none" stroke="{OURO}" stroke-width="3" opacity="{.25 + (i % 3) * .1:.2f}"/>' for i in range(14))
    return f'<svg viewBox="0 0 1080 900" width="1080" height="900">{linhas}</svg>'

def svg_balanca(w=220):
    return (f'<svg viewBox="0 0 400 360" width="{w}" height="{w*360//400}" fill="none" stroke="{OURO}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M200 40 V320 M120 320 H280 M60 90 H340"/><circle cx="200" cy="40" r="14" fill="{OURO}"/>'
            f'<path d="M60 90 L20 200 M60 90 L100 200 M340 90 L300 200 M340 90 L380 200"/>'
            f'<path d="M14 200 C20 250 100 250 106 200Z" fill="{OURO}"/><path d="M294 200 C300 250 380 250 386 200Z" fill="{OURO}"/></svg>')

def svg_cena_pais():
    morros = (f'<path d="M0 520 C200 430 380 470 560 420 C760 370 900 430 1080 400 V1000 H0Z" fill="#3b5d38"/>'
              f'<path d="M0 640 C240 560 460 620 700 570 C860 540 980 580 1080 560 V1000 H0Z" fill="#2f4a2a"/>'
              f'<path d="M0 760 C300 700 600 760 1080 700 V1000 H0Z" fill="#22361f"/>')
    sol = f'<circle cx="760" cy="430" r="150" fill="{OURO}"/><circle cx="760" cy="430" r="200" fill="{OURO}" opacity=".18"/>'
    cerca = "".join(f'<rect x="{60+i*90}" y="{690-i*4}" width="10" height="70" fill="#5a4630"/>' for i in range(6)) + \
            '<path d="M60 705 L520 685 M60 730 L520 710" stroke="#5a4630" stroke-width="5"/>'
    caminho = '<path d="M520 1000 C540 900 600 820 700 760 C720 750 740 745 760 740 L790 742 C740 770 680 830 660 1000Z" fill="#c9a875" opacity=".75"/>'
    def pessoa(x, y, s):
        return (f'<g transform="translate({x} {y}) scale({s})" fill="{TINTA}">'
                f'<ellipse cx="0" cy="-232" rx="46" ry="11"/><path d="M-24 -232 C-24 -262 -14 -270 0 -270 C14 -270 24 -262 24 -232Z"/>'
                f'<circle cx="0" cy="-210" r="22"/><path d="M-34 -186 C-38 -120 -34 -80 -26 -76 L26 -76 C34 -80 38 -120 34 -186 C20 -194 -20 -194 -34 -186Z"/>'
                f'<path d="M-22 -80 L-30 0 L-14 0 L-4 -70 L4 -70 L14 0 L30 0 L22 -80Z"/></g>')
    braco = f'<path d="M690 742 C700 760 720 770 752 768" stroke="{TINTA}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    return (f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{sol}{morros}{cerca}{caminho}'
            f'{pessoa(660, 820, 1.25)}{pessoa(780, 812, .78)}{braco}</svg>')

def svg_mesa_contador():
    linhas = "".join(f'<line x1="{x0}" y1="{150+i*34}" x2="{x0+250}" y2="{150+i*34}" stroke="#b9ad8c" stroke-width="3"/>' for x0 in (150, 450) for i in range(10))
    nums = "".join(f'<text x="{x0+240}" y="{176+i*34}" text-anchor="end" font-family="HN" font-size="22" fill="{TINTA}" opacity=".7">{n}</text>'
                   for x0 in (150, 450) for i, n in enumerate(["1.250", "3.480", "920", "12.300", "4.075", "860", "2.140", "7.910", "530"]))
    teclas = "".join(f'<rect x="{772+c*46}" y="{512+r*44}" width="36" height="34" rx="6" fill="{CREME if (r, c) != (3, 3) else OURO}"/>' for r in range(4) for c in range(4))
    return (f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">'
            f'<rect x="110" y="90" width="620" height="460" rx="10" fill="#f3ecd6" transform="rotate(-4 420 320)"/>'
            f'<g transform="rotate(-4 420 320)"><line x1="420" y1="100" x2="420" y2="540" stroke="#c9bd98" stroke-width="6"/>{linhas}{nums}'
            f'<text x="150" y="128" font-family="HN" font-weight="700" font-size="26" fill="{BORDO}">RECEITAS</text>'
            f'<text x="450" y="128" font-family="HN" font-weight="700" font-size="26" fill="{BORDO}">DESPESAS</text></g>'
            f'<rect x="750" y="420" width="230" height="330" rx="26" fill="{TINTA}" transform="rotate(8 865 585)"/>'
            f'<g transform="rotate(8 865 585)"><rect x="772" y="440" width="186" height="56" rx="8" fill="#2e3a24"/>'
            f'<text x="948" y="480" text-anchor="end" font-family="HN" font-size="30" fill="{OURO}">36.465</text>{teclas}</g>'
            f'<path d="M220 640 L560 720" stroke="{OURO}" stroke-width="16" stroke-linecap="round"/><path d="M560 720 L590 727" stroke="{TINTA}" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="300" cy="820" r="92" fill="{CREME}"/><circle cx="300" cy="820" r="70" fill="#4a2a14"/><path d="M392 800 C440 800 440 860 392 850" fill="none" stroke="{CREME}" stroke-width="16"/>'
            f'<g fill="none" stroke="{TINTA}" stroke-width="8"><circle cx="640" cy="860" r="52"/><circle cx="770" cy="860" r="52"/><path d="M692 858 C700 842 710 842 718 858"/></g></svg>')

def svg_natal_sede():
    import random
    rnd = random.Random(11)
    estrelas = "".join(f'<circle cx="{rnd.randint(10, 1070)}" cy="{rnd.randint(10, 520)}" r="{rnd.choice([2, 2, 3, 4])}" fill="{CREME}" opacity="{rnd.uniform(.35, .9):.2f}"/>' for _ in range(90))
    raios = "".join(f'<line x1="0" y1="0" x2="0" y2="-{rnd.randint(120, 230)}" transform="rotate({a})"/>' for a in range(0, 360, 20))
    estrela = (f'<g transform="translate(540 190)"><g stroke="{OURO}" stroke-width="3" opacity=".6">{raios}</g>'
               f'<path d="M0,-90 L18,-18 L90,0 L18,18 L0,90 L-18,18 L-90,0 L-18,-18Z" fill="{OURO}"/></g>')
    morro = f'<path d="M0 760 C260 690 520 720 760 680 C900 660 1000 680 1080 670 V1000 H0Z" fill="#1d2b18"/>'
    janela = lambda x, y: f'<rect x="{x}" y="{y}" width="56" height="70" fill="#f2c96b"/><path d="M{x+28} {y} V{y+70} M{x} {y+35} H{x+56}" stroke="#7a4a1e" stroke-width="6"/>'
    casa = (f'<path d="M250 560 L540 420 L830 560Z" fill="{BORDO}"/><rect x="290" y="560" width="500" height="200" fill="{CREME}"/>'
            + janela(330, 600) + janela(430, 600) + janela(640, 600) + janela(720, 600)
            + f'<rect x="520" y="640" width="60" height="120" fill="#7a4a1e"/><circle cx="568" cy="700" r="5" fill="{OURO}"/>'
            f'<path d="M290 560 H790" stroke="#4a1c0b" stroke-width="8"/>')
    arvore = (f'<path d="M900 520 L960 640 L840 640Z" fill="#3b5d38"/><path d="M900 470 L950 570 L850 570Z" fill="#41663e"/>'
              f'<rect x="892" y="640" width="16" height="40" fill="#5a3d22"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>' for x, y, c in [(880, 600, OURO), (925, 615, BORDO), (900, 545, OURO), (870, 630, CREME), (940, 635, OURO)]))
    cerca = "".join(f'<rect x="{30+i*60}" y="700" width="8" height="70" fill="#5a4630"/>' for i in range(4)) + '<path d="M30 715 H218 M30 740 H218" stroke="#5a4630" stroke-width="5"/>'
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{estrelas}{estrela}{morro}{casa}{arvore}{cerca}</svg>'

def svg_amanhecer_lavoura():
    sol = (f'<circle cx="540" cy="520" r="320" fill="{OURO}" opacity=".12"/><circle cx="540" cy="520" r="230" fill="{OURO}"/>'
           + "".join(f'<rect x="-5" y="-470" width="10" height="140" rx="5" fill="{OURO}" opacity="{.8 if a % 30 == 0 else .4}" transform="translate(540 520) rotate({a})"/>' for a in range(-80, 81, 16)))
    chao = f'<rect x="0" y="520" width="1080" height="480" fill="#2a1d12"/>'
    sulcos = "".join(f'<path d="M540 520 L{x} 1000" stroke="{OURO}" stroke-width="{3 if abs(x-540) > 400 else 4}" opacity=".55"/>' for x in range(-900, 1981, 120))
    plantas = "".join(f'<path d="M{540 + (x-540)*t:.0f} {520 + 480*t:.0f} l-{6*t+2:.0f} -{20*t+6:.0f} M{540 + (x-540)*t:.0f} {520 + 480*t:.0f} l{6*t+2:.0f} -{20*t+6:.0f}" stroke="#6fb552" stroke-width="{2+3*t:.1f}" stroke-linecap="round"/>'
                      for x in range(-900, 1981, 120) for t in (.35, .55, .75, .95))
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{sol}{chao}{sulcos}{plantas}<rect x="0" y="512" width="1080" height="10" fill="{VERDE}"/></svg>'

def L_livre(d):
    fundo, tinta = d.get("fundo", VERDE), d.get("tinta", CREME)
    claro = d.get("claro", fundo not in (CREME,))
    return (f'<div class="s" id="{d["id"]}" style="background:{fundo};color:{tinta}">{d["html"]}'
            f'<div class="topo">{chip(d["data"], "" if claro else "tinta")}</div>{pe(claro)}</div>')

# ---------------------------------------------------------------- moldes
def pe(claro=True, cor=None):
    return f'<div class="pe"><img src="{LOGO_C if claro else LOGO_E}"></div>'

def chip(t, cls=""):
    return f'<span class="chip {cls}">{t}</span>'

def L_full(d):
    return f'''<div class="s esc" id="{d["id"]}"><img class="cheia" src="{IMG}{d["foto"]}" style="object-position:{d.get("foco", "center")}">
<div class="veu" style="background:linear-gradient(180deg,rgba(18,22,15,.55) 0,rgba(18,22,15,0) 18%,rgba(18,22,15,0) 42%,{d.get("veu", "rgba(18,22,15,.92)")} 70%,{d.get("veu", "rgba(18,22,15,.97)")} 100%)"></div>
<div class="topo">{chip(d["data"])}</div>
<div class="baixo"><h1>{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe()}</div>'''

def L_card(d):
    fundo, tinta = d.get("fundo", CREME), d.get("tinta", TINTA)
    claro = fundo != CREME
    src = d.get("src") or IMG + d["foto"]
    return f'''<div class="s" id="{d["id"]}" style="background:{fundo};color:{tinta}">
<div class="topo">{chip(d["data"], "" if claro else "tinta")}</div>
<div class="cartao" style="{d.get("cart", "")}"><img src="{src}" style="object-position:{d.get("foco", "center")}"></div>
<div class="meio" style="top:{d.get("ytexto", 1130)}px"><p class="kick">{d["kick"]}</p><h1 class="m" style="{d.get("h1", "")}">{d["titulo"]}</h1><p class="msg" style="{d.get("ms", "")}">{d["msg"]}</p></div>{pe(claro)}</div>'''

def L_circulo(d):
    fundo = d.get("fundo", BORDO)
    return f'''<div class="s esc" id="{d["id"]}" style="background:{fundo}">
<div class="topo">{chip(d["data"], "creme")}</div>
<div class="anel"><img src="{IMG}{d["foto"]}" style="object-position:{d.get("foco", "center")}"></div>
<div class="meio cen" style="top:1080px"><h1 class="m">{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe()}</div>'''

def L_moldura(d):
    src = d.get("src") or IMG + d["foto"]
    return f'''<div class="s esc" id="{d["id"]}"><img class="cheia" src="{src}" style="object-position:{d.get("foco", "center")};filter:brightness(.82) saturate(.9)">
<div class="veu" style="background:linear-gradient(180deg,rgba(18,22,15,0) 72%,rgba(18,22,15,.97) 94%)"></div><div class="borda"></div>
<div class="caixa"><p class="kick">{d["data"]}</p><h1 class="m">{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe()}</div>'''

def L_split(d):
    cor = d.get("fundo", VERDE)
    return f'''<div class="s esc" id="{d["id"]}" style="background:{cor}">
<div class="metade"><img src="{IMG}{d["foto"]}" style="object-position:{d.get("foco", "center")}"></div>
<div class="corte" style="border-bottom-color:{cor}"></div>
<div class="topo">{chip(d["data"])}</div>
<div class="meio" style="top:1170px"><h1>{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe()}</div>'''

def L_numero(d):
    fundo, tinta, destaque = d.get("fundo", CREME), d.get("tinta", TINTA), d.get("destaque", BORDO)
    claro = fundo not in (CREME,)
    return f'''<div class="s" id="{d["id"]}" style="background:{fundo};color:{tinta}">{d.get("extra", "")}
<div class="topo">{chip(d["data"], "" if claro else "tinta")}</div>
<div class="numero" style="color:{destaque};{d.get("num", "")}">{d["numero"]}</div>
<div class="meio" style="top:{d.get("ytexto", 1150)}px"><p class="kick">{d["kick"]}</p><h1 class="m">{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe(claro)}</div>'''

def L_ilustra(d):
    fundo, tinta = d.get("fundo", VERDE), d.get("tinta", CREME)
    claro = fundo not in (CREME,)
    return f'''<div class="s" id="{d["id"]}" style="background:{fundo};color:{tinta}">{'<div class="listras"></div>' if d.get("listras") else ""}
<div class="topo">{chip(d["data"], "" if claro else "tinta")}</div>
<div class="desenho" style="top:{d.get("ydes", 260)}px">{d["svg"]}</div>
<div class="meio{' cen' if d.get('centro') else ''}" style="top:{d.get("ytexto", 1100)}px"><p class="kick">{d["kick"]}</p><h1 class="m" style="{d.get("h1", "")}">{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe(claro)}</div>'''

L = dict(livre=L_livre, full=L_full, card=L_card, circulo=L_circulo, moldura=L_moldura, split=L_split, numero=L_numero, ilustra=L_ilustra)

pino, ramo = svg_pino_cafe()

DATAS = [
 # ---------------------------------------------------------------- 2026
 dict(id="n26", ano=2026, arq="24-12-natal", L="ilustra", data="24 de dezembro", svg=svg_estrela(), listras=True, centro=True, ydes=260, ytexto=1060, h1="font-size:150px",
      kick="Natal", titulo="Feliz Natal", msg="Que a mesa cheia e a família reunida<br>sejam a melhor colheita do ano."),
 dict(id="v26", ano=2026, arq="31-12-ano-novo", L="ilustra", data="31 de dezembro", fundo="#0d120b", svg=svg_fogos(), ydes=250, centro=True, ytexto=1000,
      kick="Feliz ano novo", titulo="2027", h1="font-size:300px;color:#b8943d;letter-spacing:-.06em", msg="Que venha um ano de boa safra.<br>Obrigado pela confiança em 2026."),
 # ---------------------------------------------------------------- 2027
 dict(id="d01", ano=2027, arq="24-01-dia-do-aposentado", L="livre", data="24 de janeiro", fundo=CREME, tinta=TINTA, claro=False,
      html=f'<div class="arco"><img src="{IMG}aposentado-campo.jpg" style="object-position:center 45%"></div><div class="chapeu-canto">{svg_chapeu_gancho()}</div>'
           + '<div class="meio" style="top:1220px"><p class="kick">Dia do Aposentado</p><h1 class="m" style="font-size:96px">Hora do merecido<br>descanso.</h1><p class="msg">Uma vida de trabalho merece<br>descanso com dignidade.</p></div>'),
 dict(id="d02", ano=2027, arq="22-03-dia-mundial-da-agua", L="livre", data="22 de março", fundo="#123445",
      html=f'<div class="gotas"></div><div class="gota"><img src="{IMG}agua-aspersao.jpg" style="object-position:center 60%"></div>'
           + '<div class="meio cen" style="top:1250px"><p class="kick">Dia Mundial da Água</p><h1 class="m" style="font-size:110px">Cuidar da água<br>é cuidar da safra.</h1><p class="msg">Uso consciente hoje, lavoura viva amanhã.</p></div>'),
 dict(id="d03", ano=2027, arq="15-04-dia-da-conservacao-do-solo", L="livre", data="15 de abril", fundo="#1c140c",
      html=f'<div class="desenho" style="top:1020px">{svg_perfil_solo()}</div>'
           + '<div class="meio" style="top:300px"><p class="kick">Dia Nacional da Conservação do Solo</p><h1 style="font-size:118px">A terra bem<br>cuidada é a<br>herança que<br>mais rende.</h1></div>'),
 dict(id="d04", ano=2027, arq="01-05-dia-do-trabalhador", L="split", data="1º de maio", foto="trabalhador.jpg", fundo="#2a1a10", foco="center 40%",
      titulo="Dia do<br>Trabalhador", msg="A quem acorda antes do sol<br>e faz o país andar, nossa homenagem."),
 dict(id="d05", ano=2027, arq="09-05-dia-das-maes", L="card", data="9 de maio", foto="mae-bebe-costas-pasto.jpg", foco="center 55%", fundo=CREME, tinta=TINTA, cart="height:840px", ytexto=1150,
      kick="Com carinho", titulo="Feliz Dia<br>das Mães", h1="font-size:128px", ms="font-size:50px", msg="Às mães que dividem o dia<br>entre a lida e a família."),
 dict(id="d06", ano=2027, arq="24-05-dia-nacional-do-cafe", L="full", data="24 de maio", foto="cafe.jpg", foco="center 30%", veu="rgba(74,28,11,.94)",
      titulo="Dia Nacional<br>do Café", msg="Ao cafeicultor do Cerrado Mineiro,<br>que faz da nossa região terra de café."),
 dict(id="d07", ano=2027, arq="25-05-dia-do-trabalhador-rural", L="full", data="25 de maio", foto="aposentado.jpg", foco="center 40%",
      titulo="Dia do<br>Trabalhador Rural", msg="Ninguém conhece a terra<br>como quem trabalha nela."),
 dict(id="d08", ano=2027, arq="05-06-dia-mundial-do-meio-ambiente", L="split", data="5 de junho", foto="meio-ambiente.jpg", fundo="#1e3322", foco="center",
      titulo="Dia Mundial do<br>Meio Ambiente", msg="No campo, produzir<br>e preservar andam juntos."),
 dict(id="d09", ano=2027, arq="03-07-dia-do-cooperativismo", L="card", data="3 de julho", foto="cooperativismo.jpg", fundo=VERDE, tinta=CREME, foco="center",
      kick="Dia Internacional do Cooperativismo", titulo="Juntos, o produtor<br>vai mais longe.", msg="Às cooperativas e a quem faz parte delas."),
 dict(id="d10", ano=2027, arq="28-07-dia-do-agricultor", L="full", data="28 de julho", foto="agricultor.jpg", foco="center 70%", veu="rgba(46,24,10,.94)",
      titulo="Dia do<br>Agricultor", msg="Toda mesa cheia começa<br>nas mãos de um agricultor."),
 dict(id="d11", ano=2027, arq="08-08-dia-dos-pais", L="livre", data="8 de agosto", fundo="#1a2414",
      html=f'<div class="desenho" style="top:0">{svg_cena_pais()}</div>'
           + '<div class="meio" style="top:1110px"><p class="kick">Feliz Dia dos Pais</p><h1 style="font-size:124px">O exemplo<br>passa de pai<br>pra filho.</h1><p class="msg">Ao pai que ensinou o valor da terra<br>com o próprio trabalho.</p></div>'),
 dict(id="d12", ano=2027, arq="11-08-dia-do-advogado", L="livre", data="11 de agosto", fundo=VERDE,
      html='<div class="listras"></div><div class="fantasma">11</div>'
           + f'<div class="cartao" style="top:560px;height:520px;box-shadow:0 0 0 4px {OURO},0 30px 60px rgba(0,0,0,.45)"><img src="{EQ}socios-4.jpg" style="object-position:center"></div>'
           + f'<div class="desenho" style="top:250px;justify-content:flex-start;left:96px">{svg_balanca(230)}</div>'
           + '<div class="meio" style="top:1180px"><p class="kick">11 de agosto</p><h1 style="font-size:150px">Dia do<br>Advogado</h1><p class="msg">A quem escolheu defender<br>o direito de quem produz.</p></div>'),
 dict(id="d13", ano=2027, arq="28-08-aniversario-de-araguari", L="livre", data="28 de agosto", fundo=VERDE,
      html=f'<div class="desenho" style="top:290px">{svg_bandeira_araguari(880)}</div><div class="desenho" style="top:920px">{svg_bando_periquitos()}</div>'
           + '<div class="meio" style="top:1270px"><p class="kick">Feliz aniversário</p><h1 style="font-size:170px">Araguari</h1><p class="msg">A cidade que é a nossa casa.<br>Parabéns a quem vive e trabalha aqui.</p></div>'),
 dict(id="d14", ano=2027, arq="09-09-dia-do-medico-veterinario", L="livre", data="9 de setembro", fundo="#2f4a2a",
      html=f'<div class="anel" style="top:330px"><img src="{IMG}veterinario.jpg" style="object-position:center 60%"></div><div class="desenho" style="top:230px">{svg_estetoscopio()}</div>'
           + '<div class="meio cen" style="top:1220px"><p class="kick">9 de setembro</p><h1 class="m" style="font-size:104px">Dia do Médico<br>Veterinário</h1><p class="msg">Ao parceiro que cuida<br>da saúde do rebanho.</p></div>'),
 dict(id="d15", ano=2027, arq="21-09-dia-da-arvore", L="full", data="21 de setembro", foto="ipe.jpg", foco="center", veu="rgba(18,30,22,.94)",
      titulo="Dia da<br>Árvore", msg="Quem planta uma árvore<br>pensa nas próximas gerações."),
 dict(id="d16", ano=2027, arq="22-09-dia-do-contador", L="livre", data="22 de setembro", fundo="#7a4a2a",
      html='<div class="madeira"></div>' + f'<div class="desenho" style="top:190px">{svg_mesa_contador()}</div>'
           + '<div class="meio" style="top:1210px"><p class="kick">Dia do Contador</p><h1 class="m" style="font-size:110px">Parceiro de mesa<br>no planejamento.</h1><p class="msg">A quem divide com a gente o cuidado<br>com o patrimônio do produtor.</p></div>'),
 dict(id="d17", ano=2027, arq="30-09-dia-da-secretaria", L="card", data="30 de setembro", src=EQ + "c_janaina.jpg", fundo=BORDO, tinta=CREME, foco="center 30%",
      kick="Dia da Secretária", titulo="A primeira voz<br>de quem nos procura.", msg="Obrigado, Janaina, pelo cuidado<br>com cada pessoa que atendemos."),
 dict(id="d18", ano=2027, arq="01-10-dia-nacional-do-idoso", L="moldura", data="1º de outubro", foto="idoso.jpg", foco="center",
      titulo="Dia Nacional do Idoso", msg="Respeito a quem construiu<br>o campo que temos hoje."),
 dict(id="d19", ano=2027, arq="05-10-dia-da-micro-e-pequena-empresa", L="livre", data="5 de outubro", fundo="#2a2016",
      html=f'<div class="desenho" style="top:290px">{svg_armazem()}</div>'
           + '<div class="meio" style="top:1160px"><p class="kick">Dia da Micro e Pequena Empresa</p><h1 class="m" style="font-size:108px">Todo grande<br>negócio começou<br>pequeno.</h1><p class="msg">A quem empreende no campo e na cidade.</p></div>'),
 dict(id="d20", ano=2027, arq="12-10-dia-do-engenheiro-agronomo", L="full", data="12 de outubro", foto="agronomo.jpg", foco="center 40%",
      titulo="Dia do Engenheiro<br>Agrônomo", msg="Ciência e campo, lado a lado<br>com o produtor."),
 dict(id="d21", ano=2027, arq="14-10-dia-da-pecuaria", L="split", data="14 de outubro", foto="nelore-pasto-serra.jpg", fundo="#3a2a18", foco="center 60%",
      titulo="Dia da<br>Pecuária", msg="Ao pecuarista que cuida<br>do rebanho de sol a sol."),
 dict(id="d22", ano=2027, arq="16-10-dia-mundial-da-alimentacao", L="card", data="16 de outubro", foto="alimentacao.jpg", fundo=CREME, tinta=TINTA, foco="center 60%",
      kick="Dia Mundial da Alimentação", titulo="O alimento<br>nasce no campo.", msg="Obrigado a quem põe<br>comida na mesa do Brasil."),
 dict(id="d23", ano=2027, arq="15-11-proclamacao-da-republica", L="numero", data="15 de novembro", numero="15", fundo=VERDE, tinta=CREME, destaque=OURO, num="font-size:700px;top:330px",
      extra=f'<div class="desenho" style="top:150px">{svg_estrelas()}</div>', ytexto=1180,
      kick="Proclamação da República", titulo="As instituições<br>que nos protegem.", msg="São elas que garantem<br>os direitos de cada cidadão."),
 dict(id="d24", ano=2027, arq="30-11-estatuto-da-terra-63-anos", L="livre", data="30 de novembro", fundo=CREME, tinta=TINTA, claro=False,
      html=f'<div class="desenho" style="top:220px">{svg_curvas_terra()}</div><div class="numero" style="color:{BORDO};font-size:700px;top:330px">63</div>'
           + '<div class="selo-lei">Lei nº 4.504<br><b>30 · 11 · 1964</b></div>'
           + '<div class="meio" style="top:1210px"><p class="kick">Estatuto da Terra</p><h1 class="m" style="font-size:96px">63 anos da lei<br>que rege o campo.</h1><p class="msg">Lei 4.504, de 30 de novembro de 1964,<br>a base do direito agrário.</p></div>'),
 dict(id="d25", ano=2027, arq="05-12-dia-mundial-do-solo", L="full", data="5 de dezembro", foto="solo-vermelho.jpg", foco="center", veu="rgba(60,20,8,.94)",
      titulo="Dia Mundial<br>do Solo", msg="Solo vivo, fazenda viva."),
 dict(id="d26", ano=2027, arq="08-12-dia-da-justica", L="moldura", data="8 de dezembro", foto="justica-223.jpg", foco="center 45%",
      titulo="Dia da Justiça", msg="A justiça começa no respeito<br>a cada direito."),
 dict(id="n27", ano=2027, arq="24-12-natal", L="livre", data="24 de dezembro", fundo="#0e1a12",
      html=f'<div class="desenho" style="top:120px">{svg_natal_sede()}</div>'
           + '<div class="meio cen" style="top:1160px"><p class="kick">24 de dezembro</p><h1 style="font-size:170px">Feliz Natal</h1><p class="msg">Que a família reunida seja<br>o melhor presente do ano.</p></div>'),
 dict(id="v27", ano=2027, arq="31-12-ano-novo", L="livre", data="31 de dezembro", fundo=VERDE,
      html=f'<div class="desenho" style="top:120px">{svg_amanhecer_lavoura()}</div>'
           + '<div class="meio cen" style="top:1140px"><p class="kick">Feliz ano novo</p><h1 style="font-size:270px;color:#b8943d;letter-spacing:-.06em">2028</h1><p class="msg">Que o novo ano nasça<br>com boas safras e boas notícias.</p></div>'),
]

CSS = f'''@font-face{{font-family:HN;src:url({G}/fontes/helvetica/HelveticaNeueLight.otf);font-weight:300}}
@font-face{{font-family:HN;src:url({G}/fontes/helvetica/HelveticaNeueRoman.otf);font-weight:400}}
@font-face{{font-family:HN;src:url({G}/fontes/helvetica/HelveticaNeueBold.otf);font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#777;font-family:HN}}
.s{{position:relative;width:1080px;height:1920px;overflow:hidden;margin:20px;background:{VERDE};color:{CREME}}}
.s::after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.14;mix-blend-mode:overlay;z-index:9;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
.listras{{position:absolute;inset:0;opacity:.025;background:repeating-linear-gradient(90deg,#000 0 43px,{CREME} 43px 58px,#000 58px 102px,{CREME} 102px 188px)}}
.topo{{position:absolute;top:150px;left:96px;right:96px;z-index:3}}
.chip{{display:inline-block;font:700 24px HN;letter-spacing:.14em;text-transform:uppercase;padding:12px 22px;border-radius:8px;background:{OURO};color:{TINTA}}}
.chip.tinta{{background:{TINTA};color:{CREME}}} .chip.creme{{background:{CREME};color:{TINTA}}}
.cheia{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.veu{{position:absolute;inset:0}}
.baixo{{position:absolute;left:96px;right:96px;bottom:290px;z-index:3}}
h1{{font:700 128px/.98 HN;letter-spacing:-.045em}}
h1.m{{font-size:84px;line-height:1.04;letter-spacing:-.04em}}
.kick{{font:400 30px HN;letter-spacing:.14em;text-transform:uppercase;color:{OURO};margin-bottom:26px}}
.msg{{font:300 42px/1.36 HN;margin-top:36px;opacity:.94}}
.meio{{position:absolute;left:96px;right:96px;z-index:3}} .cen{{text-align:center}}
.pe{{position:absolute;left:96px;right:96px;bottom:110px;z-index:4}} .pe img{{height:64px}}
.cartao{{position:absolute;left:80px;right:80px;top:260px;height:800px;border-radius:30px;overflow:hidden}}
.cartao img,.anel img,.metade img{{width:100%;height:100%;object-fit:cover;display:block}}
.anel{{position:absolute;left:190px;top:290px;width:700px;height:700px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 14px rgba(235,227,200,.12),0 0 0 4px {OURO} inset}}
.anel::after{{content:"";position:absolute;inset:0;border-radius:50%;box-shadow:inset 0 0 0 5px {OURO}}}
.borda{{position:absolute;inset:60px;border:3px solid {OURO};z-index:2}}
.caixa{{position:absolute;left:120px;right:120px;bottom:300px;padding:64px 60px;background:rgba(18,22,15,.9);z-index:3}}
.caixa .kick{{margin-bottom:20px}}
.metade{{position:absolute;left:0;right:0;top:0;height:1060px}}
.corte{{position:absolute;left:0;right:0;top:960px;height:0;border-left:1080px solid transparent;border-bottom:100px solid}}
.numero{{position:absolute;left:70px;right:70px;top:250px;font:700 560px/.82 HN;letter-spacing:-.07em;z-index:2}}
.desenho{{position:absolute;left:0;right:0;display:flex;justify-content:center;z-index:2}}
.arco{{position:absolute;left:110px;right:110px;top:250px;height:900px;border-radius:430px 430px 0 0;overflow:hidden;box-shadow:0 0 0 4px {OURO}}}
.arco img{{width:100%;height:100%;object-fit:cover}}
.chapeu-canto{{position:absolute;right:40px;top:800px;transform:scale(.68);transform-origin:right top;z-index:3}}
.gota{{position:absolute;left:150px;top:250px;width:780px;height:960px;clip-path:path("M390 0 C390 0 0 470 0 650 C0 830 175 960 390 960 C605 960 780 830 780 650 C780 470 390 0 390 0Z")}}
.gota img{{width:100%;height:100%;object-fit:cover}}
.gotas{{position:absolute;inset:0;background:radial-gradient(circle at 12% 30%,rgba(235,227,200,.18) 0 18px,transparent 19px),radial-gradient(circle at 88% 22%,rgba(235,227,200,.14) 0 26px,transparent 27px),radial-gradient(circle at 84% 55%,rgba(235,227,200,.12) 0 14px,transparent 15px),radial-gradient(circle at 10% 62%,rgba(235,227,200,.1) 0 22px,transparent 23px)}}
.fantasma{{position:absolute;right:60px;top:180px;text-align:right;font:700 470px/.82 HN;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:3px rgba(184,148,61,.45)}}
.madeira{{position:absolute;inset:0;background:repeating-linear-gradient(176deg,rgba(0,0,0,.08) 0 3px,transparent 3px 26px),linear-gradient(180deg,#8a5634,#5e3820 62%,#2a1a10 72%)}}
.selo-lei{{position:absolute;right:96px;top:900px;width:250px;height:250px;border-radius:50%;border:4px solid {TINTA};display:flex;align-items:center;justify-content:center;text-align:center;font:400 30px/1.3 HN;transform:rotate(-12deg);z-index:3}}
.selo-lei b{{font-weight:700}}
.duo{{display:flex;flex-direction:column;align-items:center}} .duo svg+svg{{margin-top:-150px}}
.esc h1,.esc .msg{{text-shadow:0 2px 24px rgba(0,0,0,.25)}}
'''

def main():
    corpo = "\n".join(L[d["L"]](d) for d in DATAS)
    (AQUI / "datas-comemorativas-stories.html").write_text(
        f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>\n{corpo}\n</body></html>', encoding="utf8")
    print(" ".join(d["id"] for d in DATAS))

if __name__ == "__main__":
    main()
