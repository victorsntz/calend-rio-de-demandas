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


# ---------------------------------------------------------------- desenhos da rodada 3 (datas que a FTG pediu em 16/12)
def _pessoa_chapeu(x, y, s, cor, cabelo=False):
    c = (f'<path d="M-30 -214 C-44 -180 -40 -150 -30 -140 L-18 -170Z" fill="{cor}"/>' if cabelo else "")
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{cor}">'
            f'<ellipse cx="0" cy="-232" rx="50" ry="12"/><path d="M-26 -232 C-26 -264 -14 -272 0 -272 C14 -272 26 -264 26 -232Z"/>'
            f'<circle cx="0" cy="-208" r="22"/>{c}<path d="M-34 -184 C-40 -120 -36 -82 -28 -76 L28 -76 C36 -82 40 -120 34 -184 C20 -192 -20 -192 -34 -184Z"/>'
            f'<path d="M-24 -80 L-32 0 L-14 0 L-4 -66 L4 -66 L14 0 L32 0 L24 -80Z"/></g>')

def svg_mulher_campo():
    sol = f'<circle cx="300" cy="420" r="210" fill="{OURO}"/><circle cx="300" cy="420" r="290" fill="{OURO}" opacity=".14"/>'
    morros = (f'<path d="M0 560 C220 500 420 540 640 490 C820 450 960 500 1080 480 V1000 H0Z" fill="#7a3a1c"/>'
              f'<path d="M0 680 C260 620 520 660 760 610 C900 590 1000 610 1080 600 V1000 H0Z" fill="#4a1c0b"/>')
    fileiras = "".join(f'<path d="M{x} 1000 C{x+40} 860 {540+(x-540)*.3:.0f} 740 {540+(x-540)*.18:.0f} 690" fill="none" stroke="{OURO}" stroke-width="3" opacity=".35"/>' for x in range(-300, 1400, 110))
    girassois = "".join(f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0 V120" stroke="#3b5d38" stroke-width="8"/>'
                        + "".join(f'<ellipse cx="0" cy="-34" rx="12" ry="30" fill="{OURO}" transform="rotate({a})"/>' for a in range(0, 360, 30))
                        + f'<circle r="22" fill="#3a2414"/></g>' for x, y, k in [(120, 760, .9), (220, 800, .7), (930, 740, 1), (1010, 820, .75)])
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{sol}{morros}{fileiras}{girassois}{_pessoa_chapeu(560, 740, 1.5, TINTA, True)}</svg>'

def svg_pascoa():
    toalha = "".join(f'<rect x="{i*90}" y="640" width="45" height="360" fill="{BORDO}" opacity=".85"/>' for i in range(13)) + \
             "".join(f'<rect x="0" y="{640+i*90}" width="1080" height="45" fill="{BORDO}" opacity=".45"/>' for i in range(4))
    pao = (f'<ellipse cx="540" cy="660" rx="300" ry="54" fill="#5a3416" opacity=".35"/>'
           f'<path d="M260 640 C260 470 400 400 540 400 C680 400 820 470 820 640Z" fill="#c98a45"/>'
           f'<path d="M300 600 C320 500 420 450 540 450" fill="none" stroke="#e2b276" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
           + "".join(f'<path d="M{x} {470+abs(x-540)*.25:.0f} q24 40 0 80" fill="none" stroke="#8a5428" stroke-width="9" stroke-linecap="round"/>' for x in (420, 500, 580, 660)))
    trigo = lambda x, r: (f'<g transform="translate({x} 640) rotate({r})"><path d="M0 0 V-420" stroke="{OURO}" stroke-width="6"/>'
                          + "".join(f'<ellipse cx="{-14 if i%2 else 14}" cy="{-260-i*24}" rx="11" ry="24" fill="{OURO}" transform="rotate({-25 if i%2 else 25} {-14 if i%2 else 14} {-260-i*24})"/>' for i in range(7)) + '</g>')
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{toalha}{trigo(170,-14)}{trigo(230,-4)}{trigo(870,8)}{trigo(930,18)}{pao}</svg>'

def svg_bandeira_minas(w=860):
    VM = "#d8191f"
    import math
    lema = "LIBERTAS QUÆ SERA TAMEN"
    return (f'<svg viewBox="0 0 900 640" width="{w}" height="{w*640//900}" style="box-shadow:0 18px 50px rgba(0,0,0,.3)"><rect width="900" height="640" fill="#fff"/>'
            f'<defs><path id="arcoMG" d="M190 380 A260 260 0 1 1 710 380"/></defs>'
            f'<path d="M450 150 L610 430 L290 430Z" fill="{VM}"/>'
            f'<text font-family="HN" font-weight="700" font-size="46" fill="{VM}" letter-spacing="4"><textPath href="#arcoMG" startOffset="50%" text-anchor="middle">{lema}</textPath></text></svg>')

def svg_planeta_terra():
    fileiras = "".join(f'<path d="M{150+i*60} 560 C{250+i*40} 470 {830-i*40} 470 {930-i*60} 560" fill="none" stroke="#2f4a2a" stroke-width="10" opacity=".5"/>' for i in range(6))
    return (f'<svg viewBox="0 0 1080 1080" width="1000" height="1000">'
            f'<circle cx="540" cy="620" r="460" fill="#1f5a7a"/><circle cx="540" cy="620" r="460" fill="url(#luzT)"/>'
            f'<defs><radialGradient id="luzT" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient>'
            f'<clipPath id="globoT"><circle cx="540" cy="620" r="460"/></clipPath></defs>'
            f'<g clip-path="url(#globoT)"><path d="M0 560 C200 470 880 470 1080 560 V1100 H0Z" fill="#4f8a3a"/>{fileiras}'
            f'<path d="M0 760 C300 690 780 690 1080 760 V1100 H0Z" fill="#9a4a24"/>'
            + "".join(f'<path d="M{x} 1100 L540 700" stroke="#7a3a1c" stroke-width="6" opacity=".6"/>' for x in range(-200, 1300, 120)) +
            f'</g><circle cx="540" cy="620" r="460" fill="none" stroke="{OURO}" stroke-width="6"/>'
            f'<g transform="translate(360 0)"><rect x="-6" y="380" width="12" height="90" fill="#5a3d22"/><circle cx="0" cy="350" r="56" fill="#3b5d38"/><circle cx="-34" cy="384" r="36" fill="#41663e"/></g>'
            f'<g transform="translate(640 400)"><path d="M-70 50 L0 0 L70 50Z" fill="{BORDO}"/><rect x="-56" y="50" width="112" height="70" fill="{CREME}"/><rect x="-12" y="76" width="24" height="44" fill="#7a4a1e"/></g>'
            f'<circle cx="860" cy="170" r="70" fill="{OURO}"/></svg>')

def svg_mata_ciliar():
    rio = f'<path d="M-40 1000 C200 820 160 640 420 560 C640 490 760 380 1120 360 L1120 460 C800 470 700 590 470 650 C260 710 300 880 140 1000Z" fill="#2d6a8a"/>'
    arv = lambda x, y, k, c: f'<g transform="translate({x} {y}) scale({k})"><rect x="-6" y="0" width="12" height="60" fill="#4a3220"/><circle cx="0" cy="-10" r="44" fill="{c}"/><circle cx="-28" cy="12" r="30" fill="{c}"/><circle cx="26" cy="14" r="28" fill="{c}"/></g>'
    beira = "".join(arv(x, y, k, c) for x, y, k, c in [(90, 820, 1, "#2f5a2c"), (170, 700, .9, "#3b6a36"), (250, 600, .8, "#2f5a2c"), (360, 500, .75, "#3b6a36"), (520, 450, .7, "#2f5a2c"), (650, 390, .65, "#3b6a36"), (800, 330, .6, "#2f5a2c"), (950, 300, .55, "#3b6a36"),
                                                    (330, 900, 1, "#3b6a36"), (440, 780, .9, "#2f5a2c"), (580, 700, .8, "#3b6a36"), (720, 620, .75, "#2f5a2c"), (880, 540, .7, "#3b6a36"), (1020, 510, .65, "#2f5a2c")])
    lavoura = "".join(f'<path d="M{560+i*70} 1000 L{900+i*30} 700" stroke="{OURO}" stroke-width="4" opacity=".5"/>' for i in range(10))
    reserva = "".join(arv(x, y, k, "#24461f") for x, y, k in [(70, 330, .7), (150, 300, .65), (230, 340, .6), (120, 400, .7), (210, 420, .6)])
    return (f'<svg viewBox="0 0 1080 1000" width="1080" height="1000"><rect width="1080" height="1000" fill="#6f8f3a"/>'
            f'<path d="M640 1000 L1080 640 V1000Z" fill="#c9a04a"/>{lavoura}{rio}{beira}{reserva}'
            f'<g font-family="HN" font-size="28" font-weight="700" fill="{CREME}"><text x="40" y="250">Reserva legal</text><text x="600" y="300" transform="rotate(-14 600 300)">APP</text></g></svg>')

def svg_latoes():
    lata = lambda x, k: (f'<g transform="translate({x} 860) scale({k})"><path d="M-110 0 V-330 C-110 -360 -70 -380 -60 -400 V-450 H60 V-400 C70 -380 110 -360 110 -330 V0Z" fill="#c9ccc8"/>'
                         f'<path d="M-110 -330 C-110 -360 -70 -380 -60 -400 V-450 H-30 V-400 C-40 -380 -80 -360 -80 -330 V0 H-110Z" fill="#fff" opacity=".35"/>'
                         f'<rect x="-114" y="-120" width="228" height="22" fill="#9aa1a5"/><rect x="-114" y="-260" width="228" height="22" fill="#9aa1a5"/>'
                         f'<rect x="-74" y="-480" width="148" height="34" rx="8" fill="#9aa1a5"/><path d="M-60 -300 C-110 -300 -110 -220 -60 -220" fill="none" stroke="#7a7f82" stroke-width="12"/></g>')
    cerca = "".join(f'<rect x="{x}" y="420" width="22" height="320" fill="#6b4a2e"/>' for x in range(30, 1080, 210)) + \
            '<rect x="0" y="470" width="1080" height="26" fill="#7a5636"/><rect x="0" y="580" width="1080" height="26" fill="#7a5636"/>'
    respingo = (f'<circle cx="820" cy="160" r="70" fill="{CREME}"/><circle cx="850" cy="140" r="64" fill="#24414f"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREME}" opacity=".7"/>' for x, y, r in [(160, 120, 4), (300, 220, 3), (460, 90, 5), (600, 260, 3), (980, 300, 4), (700, 60, 3), (90, 300, 3)]))
    copo = f'<g transform="translate(860 860)"><path d="M-70 0 L-84 -230 H84 L70 0Z" fill="#fff" opacity=".9"/><path d="M-84 -230 H84" stroke="{CREME}" stroke-width="6"/></g>'
    return (f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{cerca}<rect x="0" y="860" width="1080" height="140" fill="#3b5d38"/>'
            f'{lata(250, 1)}{lata(520, .82)}{respingo}{copo}</svg>')

def svg_minas_montanhas():
    camadas = [(380, "#5a7a4a"), (500, "#46603a"), (620, "#36502c"), (760, "#273d20")]
    out = []
    for i, (y, c) in enumerate(camadas):
        pts = f"M0 {y} " + " ".join(f"Q{x+90} {y-140+(i*37 % 90)} {x+180} {y+((x//180) % 2)*40}" for x in range(0, 1080, 180)) + " V1000 H0Z"
        out.append(f'<path d="{pts}" fill="{c}"/>')
    igreja = (f'<g transform="translate(540 700)"><rect x="-150" y="-200" width="300" height="200" fill="{CREME}"/>'
              f'<rect x="-190" y="-320" width="80" height="320" fill="{CREME}"/><rect x="110" y="-320" width="80" height="320" fill="{CREME}"/>'
              f'<path d="M-200 -320 L-150 -400 L-100 -320Z M100 -320 L150 -400 L200 -320Z" fill="{OURO}"/>'
              f'<path d="M-150 -200 C-100 -280 100 -280 150 -200Z" fill="{CREME}"/><circle cx="0" cy="-200" r="26" fill="{OURO}"/>'
              f'<path d="M-40 0 V-110 C-40 -140 40 -140 40 -110 V0Z" fill="#5a3d22"/>'
              f'<rect x="-170" y="-270" width="40" height="50" fill="#5a3d22"/><rect x="130" y="-270" width="40" height="50" fill="#5a3d22"/>'
              f'<path d="M-150 -401 V-450 M-166 -434 H-134 M150 -401 V-450 M134 -434 H166" stroke="{OURO}" stroke-width="6"/></g>')
    sol = f'<circle cx="840" cy="250" r="110" fill="{OURO}"/>'
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{sol}{"".join(out[:3])}{igreja}{out[3]}</svg>'

def svg_arvore_familia():
    galhos = (f'<path d="M540 1000 C520 820 560 720 540 600 M540 760 C460 700 360 680 280 560 M540 700 C640 640 740 620 820 500 M540 600 C520 500 470 430 420 330 M540 620 C600 520 650 440 700 340" '
              f'fill="none" stroke="#5a3d22" stroke-width="26" stroke-linecap="round"/>')
    import random
    rnd = random.Random(21)
    folhas = "".join(f'<ellipse cx="{x+rnd.randint(-60,60)}" cy="{y+rnd.randint(-50,50)}" rx="34" ry="18" fill="{rnd.choice(["#3b6a36", "#4f8a3a", "#2f5a2c", OURO])}" transform="rotate({rnd.randint(-60,60)} {x} {y})"/>'
                     for x, y in [(280, 560), (820, 500), (420, 330), (700, 340), (360, 450), (740, 440), (560, 260)] for _ in range(9))
    folhas += "".join(f'<ellipse cx="{x+rnd.randint(-90,90)}" cy="{y+rnd.randint(-70,70)}" rx="38" ry="20" fill="{rnd.choice(["#3b6a36", "#4f8a3a", "#2f5a2c", "#5fa046"])}" transform="rotate({rnd.randint(-60,60)} {x} {y})"/>'
                      for x, y in [(280, 560), (820, 500), (420, 330), (700, 340), (360, 450), (740, 440), (560, 260), (560, 380), (470, 220), (650, 220)] for _ in range(14))
    medalhoes = (f'<path d="M0 1000 H1080" stroke="#4a3220" stroke-width="4"/>' + _pessoa_chapeu(280, 1000, 1.05, CREME) +
                 f'<g transform="translate(400 1000) scale(.58)" fill="{CREME}"><circle cx="0" cy="-208" r="26"/><path d="M-34 -180 C-40 -120 -36 -82 -28 -76 L28 -76 C36 -82 40 -120 34 -180 C20 -188 -20 -188 -34 -180Z"/><path d="M-24 -80 L-32 0 L-14 0 L-4 -66 L4 -66 L14 0 L32 0 L24 -80Z"/></g>'
                 f'<path d="M314 880 C340 900 370 900 392 880" stroke="{CREME}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return f'<svg viewBox="0 0 1080 1010" width="1080" height="1010">{galhos}{folhas}{medalhoes}</svg>'

def svg_placa_vende():
    return (f'<svg viewBox="0 0 1080 900" width="1080" height="900">'
            f'<path d="M0 640 C300 590 700 620 1080 580 V900 H0Z" fill="#3b5d38"/><path d="M0 760 C400 720 700 760 1080 720 V900 H0Z" fill="#2f4a2a"/>'
            + "".join(f'<rect x="{x}" y="{560-(x//200)*6}" width="14" height="140" fill="#5a4630"/>' for x in range(40, 1080, 160)) +
            '<path d="M0 600 L1080 560 M0 640 L1080 600" stroke="#5a4630" stroke-width="5"/>'
            f'<rect x="330" y="300" width="26" height="480" fill="#6b4a2e"/><rect x="724" y="300" width="26" height="480" fill="#6b4a2e"/>'
            f'<rect x="290" y="250" width="500" height="250" fill="#8a5634" transform="rotate(-3 540 375)"/>'
            f'<rect x="306" y="266" width="468" height="218" fill="none" stroke="{CREME}" stroke-width="4" transform="rotate(-3 540 375)"/>'
            f'<text x="540" y="400" text-anchor="middle" font-family="HN" font-weight="700" font-size="84" fill="{CREME}" transform="rotate(-3 540 375)" letter-spacing="4">VENDE-SE</text></svg>')

def svg_cerrado():
    ceu = f'<defs><linearGradient id="ceuC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e98a3a"/><stop offset=".6" stop-color="#f2c36b"/><stop offset="1" stop-color="#f7dc9a"/></linearGradient></defs><rect width="1080" height="1000" fill="url(#ceuC)"/>'
    sol = f'<circle cx="540" cy="560" r="160" fill="#fff3c4" opacity=".9"/>'
    chao = f'<path d="M0 640 C300 610 700 630 1080 600 V1000 H0Z" fill="#9a7a3a"/><path d="M0 760 C360 720 700 750 1080 720 V1000 H0Z" fill="#7a5a28"/>'
    capim = "".join(f'<path d="M{x} 1000 l-14 -{h} M{x} 1000 l6 -{h+10} M{x} 1000 l20 -{h-6}" stroke="#c9a04a" stroke-width="4" stroke-linecap="round"/>' for x, h in [(40, 90), (140, 70), (260, 100), (420, 80), (620, 96), (780, 74), (900, 104), (1030, 80)])
    torta = lambda x, y, k: (f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="#3a2414" stroke-width="18" stroke-linecap="round">'
                             f'<path d="M0 0 C-10 -80 30 -120 10 -200 C0 -240 -40 -260 -70 -300 M10 -200 C40 -230 80 -240 110 -290 M-20 -120 C-60 -140 -90 -130 -120 -170"/></g>'
                             f'<g transform="translate({x} {y}) scale({k})" fill="#3d5a24"><ellipse cx="-70" cy="-320" rx="80" ry="36"/><ellipse cx="110" cy="-310" rx="90" ry="38"/><ellipse cx="-120" cy="-186" rx="60" ry="26"/><ellipse cx="20" cy="-260" rx="70" ry="30"/></g>')
    ipe = (f'<g transform="translate(830 660)"><path d="M0 0 C-6 -100 10 -180 0 -260 M0 -180 C40 -220 70 -230 90 -270 M0 -150 C-40 -180 -70 -190 -100 -230" fill="none" stroke="#3a2414" stroke-width="14" stroke-linecap="round"/>'
           + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f2c200"/>' for cx, cy, r in [(0, -300, 70), (90, -290, 54), (-100, -250, 54), (-40, -340, 44), (50, -350, 40)]) + '</g>')
    buriti = lambda x, k: (f'<g transform="translate({x} 640) scale({k})"><path d="M0 0 V-420" stroke="#5a4630" stroke-width="16"/>'
                           + "".join(f'<path d="M0 -420 Q{70*__import__("math").cos(a):.0f} {-420-70*__import__("math").sin(a):.0f} {150*__import__("math").cos(a):.0f} {-420-110*__import__("math").sin(a)+40:.0f}" stroke="#3d5a24" stroke-width="12" fill="none" stroke-linecap="round"/>' for a in [i*0.35 for i in range(10)]) + '</g>')
    lobo = (f'<g transform="translate(470 820)" fill="#b8562a"><ellipse cx="0" cy="-90" rx="110" ry="44"/>'
            f'<path d="M-96 -80 L-104 0 L-90 0 L-78 -70Z M-60 -70 L-62 0 L-48 0 L-44 -66Z M60 -70 L64 0 L78 0 L76 -70Z M92 -82 L104 0 L118 0 L106 -86Z" fill="#2a1a10"/>'
            f'<path d="M100 -110 C130 -150 150 -150 170 -140 L190 -150 L178 -120 C170 -100 140 -96 120 -90Z"/>'
            f'<path d="M150 -146 L156 -186 L170 -150Z M168 -146 L182 -180 L184 -144Z" fill="#2a1a10"/>'
            f'<path d="M-110 -100 C-150 -90 -170 -60 -180 -20 C-160 -50 -140 -66 -104 -76Z"/><path d="M-70 -126 C-20 -136 40 -136 80 -126" stroke="#2a1a10" stroke-width="12" fill="none"/></g>')
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{ceu}{sol}{chao}{buriti(150, 1)}{buriti(250, .7)}{torta(640, 700, 1)}{ipe}{capim}</svg>'

def svg_carta_obrigado():
    return (f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">'
            f'<g transform="rotate(-5 540 520)"><rect x="150" y="260" width="780" height="520" fill="#d9cfb0"/>'
            f'<path d="M150 260 L540 560 L930 260" fill="none" stroke="#b9ad8c" stroke-width="6"/>'
            f'<path d="M150 780 L460 500 M930 780 L620 500" stroke="#c9bd98" stroke-width="5"/></g>'
            f'<g transform="rotate(4 540 400)"><rect x="230" y="120" width="620" height="520" fill="#f6f1e2"/>'
            + "".join(f'<line x1="290" y1="{330+i*60}" x2="790" y2="{330+i*60}" stroke="#d6ccad" stroke-width="3"/>' for i in range(5)) +
            f'<text x="540" y="290" text-anchor="middle" font-family="HN" font-weight="300" font-size="110" fill="{TINTA}" letter-spacing="-3">Obrigado</text>'
            f'<path d="M330 420 C380 400 420 440 470 420 S560 400 600 420" fill="none" stroke="{TINTA}" stroke-width="4" opacity=".5"/>'
            f'<path d="M330 480 C400 466 460 494 540 478" fill="none" stroke="{TINTA}" stroke-width="4" opacity=".5"/></g>'
            f'<g transform="translate(700 640)"><circle r="96" fill="{BORDO}"/><circle r="72" fill="none" stroke="#8a3a1c" stroke-width="6"/>'
            f'<path d="M-90 -30 C-110 -10 -104 30 -84 40 M90 30 C110 10 104 -30 84 -40" stroke="{BORDO}" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<text x="0" y="22" text-anchor="middle" font-family="HN" font-weight="700" font-size="62" fill="{OURO}">FTG</text></g></svg>')

def svg_xicara():
    vapor = "".join(f'<path d="M{x} 380 C{x-40} 320 {x+40} 280 {x} 220 C{x-30} 180 {x+20} 140 {x} 100" fill="none" stroke="{CREME}" stroke-width="10" stroke-linecap="round" opacity=".55"/>' for x in (450, 540, 630))
    xicara = (f'<ellipse cx="540" cy="760" rx="330" ry="70" fill="{CREME}"/><ellipse cx="540" cy="750" rx="250" ry="46" fill="#d8ccab"/>'
              f'<path d="M330 430 H750 C750 620 680 740 540 740 C400 740 330 620 330 430Z" fill="{CREME}"/>'
              f'<path d="M750 480 C860 470 870 620 730 640" fill="none" stroke="{CREME}" stroke-width="34"/>'
              f'<ellipse cx="540" cy="430" rx="210" ry="40" fill="#3a1d0e"/><ellipse cx="510" cy="424" rx="80" ry="12" fill="#6a3a1c" opacity=".7"/>'
              f'<path d="M360 520 C420 540 660 540 720 520" stroke="{OURO}" stroke-width="10" fill="none"/>')
    graos = "".join(f'<g transform="translate({x} {y}) rotate({r})"><ellipse rx="30" ry="20" fill="#4a2410"/><path d="M-26 0 C-8 -6 8 6 26 0" stroke="#2a1408" stroke-width="5" fill="none"/></g>'
                    for x, y, r in [(170, 850, 20), (230, 900, -30), (120, 920, 60), (900, 860, -10), (960, 910, 40), (860, 930, 80), (300, 950, 10)])
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{vapor}{xicara}{graos}</svg>'

# ---------------------------------------------------------------- desenhos da rodada 4 (calendário do agro, 16/12)
def _vaca(x, y, k, cor):
    return (f'<g transform="translate({x} {y}) scale({k})" fill="{cor}"><ellipse cx="0" cy="-70" rx="90" ry="40"/><path d="M-40 -104 C-30 -140 -4 -140 4 -108Z"/>'
            f'<path d="M80 -86 C110 -110 130 -100 150 -84 L156 -60 C140 -50 120 -56 100 -60Z"/><path d="M128 -100 l-6 -18 M140 -98 l8 -16" stroke="{cor}" stroke-width="6"/>'
            f'<rect x="-76" y="-46" width="14" height="46"/><rect x="-46" y="-44" width="14" height="44"/><rect x="40" y="-44" width="14" height="44"/><rect x="66" y="-46" width="14" height="46"/>'
            f'<path d="M-90 -76 C-110 -60 -112 -30 -104 -10" stroke="{cor}" stroke-width="6" fill="none"/></g>')

def svg_cadeia_agro():
    ceu = f'<circle cx="880" cy="200" r="90" fill="{OURO}"/>'
    lavoura = f'<path d="M0 560 C200 520 380 540 520 520 V1000 H0Z" fill="#4f8a3a"/>' + "".join(f'<path d="M{x} 1000 L{180+x*.3:.0f} 540" stroke="{OURO}" stroke-width="3" opacity=".4"/>' for x in range(-200, 560, 70))
    estrada = f'<path d="M0 760 C300 700 600 720 1080 640 L1080 700 C640 780 300 770 0 830Z" fill="#9a7a4a"/>'
    silo = (f'<g transform="translate(560 600)">' + "".join(f'<rect x="{i*70}" y="-200" width="60" height="200" fill="#c9ccc8"/><path d="M{i*70} -200 L{i*70+30} -240 L{i*70+60} -200Z" fill="#9aa1a5"/>' for i in range(3)) + '</g>')
    caminhao = (f'<g transform="translate(250 760) rotate(-6)"><rect x="0" y="-90" width="220" height="80" fill="{BORDO}"/><rect x="220" y="-70" width="80" height="60" fill="{OURO}"/>'
                f'<rect x="236" y="-62" width="40" height="24" fill="#24414f"/><circle cx="50" cy="-6" r="20" fill="{TINTA}"/><circle cx="170" cy="-6" r="20" fill="{TINTA}"/><circle cx="260" cy="-6" r="20" fill="{TINTA}"/>'
                f'<path d="M10 -90 C60 -120 160 -120 210 -90Z" fill="{OURO}"/></g>')
    mar = f'<path d="M760 700 C880 680 980 690 1080 670 V1000 H760Z" fill="#2d6a8a"/>'
    navio = (f'<g transform="translate(860 720)"><path d="M-60 0 H200 L170 50 H-30Z" fill="{TINTA}"/>'
             + "".join(f'<rect x="{-30+i*42}" y="-36" width="38" height="36" fill="{c}"/>' for i, c in enumerate([BORDO, OURO, CREME, BORDO, OURO])) + '</g>')
    guindaste = f'<path d="M800 690 V420 H980 M800 460 L940 420 M960 420 V520" stroke="{OURO}" stroke-width="10" fill="none"/>'
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{ceu}{lavoura}{silo}{mar}{guindaste}{navio}{estrada}{caminhao}</svg>'

def svg_trator_aurora():
    ceu = f'<rect width="1080" height="620" fill="#f2c36b"/><circle cx="760" cy="600" r="200" fill="#fff3c4"/><rect y="0" width="1080" height="240" fill="#e98a3a" opacity=".5"/>'
    terra = f'<rect y="600" width="1080" height="400" fill="#5a3416"/>' + "".join(f'<path d="M540 600 L{x} 1000" stroke="#8a5428" stroke-width="10"/>' for x in range(-1200, 2300, 140))
    plantada = f'<path d="M0 600 H520 L380 1000 H0Z" fill="#4f8a3a" opacity=".85"/>'
    trator = (f'<g transform="translate(520 620)"><rect x="0" y="-150" width="200" height="100" fill="#2f7a3a"/><rect x="120" y="-250" width="110" height="110" fill="none" stroke="{TINTA}" stroke-width="10"/>'
              f'<rect x="200" y="-110" width="120" height="60" fill="#2f7a3a"/><rect x="290" y="-170" width="14" height="60" fill="{TINTA}"/>'
              f'<circle cx="60" cy="-30" r="80" fill="{TINTA}"/><circle cx="60" cy="-30" r="34" fill="{OURO}"/><circle cx="280" cy="-20" r="46" fill="{TINTA}"/><circle cx="280" cy="-20" r="18" fill="{OURO}"/>'
              f'<rect x="-160" y="-70" width="150" height="30" fill="{OURO}"/>' + "".join(f'<path d="M{-150+i*30} -40 v40" stroke="{TINTA}" stroke-width="8"/>' for i in range(5)) + '</g>')
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{ceu}{terra}{plantada}{trator}</svg>'

def svg_zootecnia():
    ficha = (f'<g transform="translate(560 120) rotate(6)"><rect x="0" y="0" width="380" height="500" fill="{CREME}"/><rect x="130" y="-24" width="120" height="44" rx="8" fill="#9aa1a5"/>'
             f'<text x="30" y="76" font-family="HN" font-weight="700" font-size="32" fill="{TINTA}">LOTE 07 · PESAGEM</text>'
             + "".join(f'<text x="30" y="{140+i*70}" font-family="HN" font-size="24" fill="{TINTA}" opacity=".7">{t}</text><rect x="150" y="{120+i*70}" width="{w}" height="26" fill="{c}"/>'
                       for i, (t, w, c) in enumerate([("jan", 90, "#4f8a3a"), ("mar", 130, "#4f8a3a"), ("mai", 160, OURO), ("jul", 190, OURO), ("set", 210, BORDO)])) + '</g>')
    saco = (f'<g transform="translate(140 260)"><path d="M0 40 C0 0 40 -10 60 10 C100 -6 200 -6 240 10 C260 -10 300 0 300 40 L320 520 H-20Z" fill="#e8e2d2"/>'
            f'<rect x="40" y="200" width="220" height="150" fill="{BORDO}"/><text x="150" y="292" text-anchor="middle" font-family="HN" font-weight="700" font-size="54" fill="{CREME}">RAÇÃO</text>'
            f'<path d="M60 10 C100 30 200 30 240 10" stroke="#b9ad8c" stroke-width="8" fill="none"/></g>')
    cocho = (f'<path d="M80 900 H1000 L960 980 H120Z" fill="#6b4a2e"/><path d="M90 900 C300 860 780 860 990 900Z" fill="#c9a04a"/>'
             + "".join(f'<circle cx="{x}" cy="{886 - (x % 3) * 6}" r="8" fill="#8a6c22"/>' for x in range(140, 960, 37)))
    fita = f'<g transform="translate(520 720) rotate(-8)"><rect x="0" y="0" width="460" height="44" fill="{OURO}"/>' + "".join(f'<path d="M{10+i*22} 0 v{14 if i % 5 else 26}" stroke="{TINTA}" stroke-width="3"/>' for i in range(21)) + '<circle cx="-10" cy="22" r="56" fill="#8a6c22"/><circle cx="-10" cy="22" r="20" fill="#5a4630"/></g>'
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{saco}{ficha}{fita}{cocho}</svg>'

def svg_milho():
    graos = "".join(f'<ellipse cx="{-70+c*28+(r%2)*14}" cy="{-300+r*30}" rx="13" ry="14" fill="{["#f2c200", "#e8b400", "#f7d14a"][(r+c) % 3]}"/>' for r in range(19) for c in range(6) if abs((-70+c*28+(r%2)*14)) < 80 - abs(r-9)*4)
    espiga = (f'<g transform="translate(540 520) rotate(-12)"><path d="M0 -330 C-90 -320 -100 -100 -90 260 C-60 300 60 300 90 260 C100 -100 90 -320 0 -330Z" fill="#e8b400"/>{graos}'
              f'<path d="M-90 280 C-200 160 -240 -40 -300 -200 C-200 -80 -150 40 -40 200Z" fill="#4f8a3a"/>'
              f'<path d="M90 280 C200 160 260 0 330 -160 C220 -60 150 60 40 200Z" fill="#3b6a36"/>'
              f'<path d="M-20 300 C-40 380 -10 430 10 470" stroke="#3b6a36" stroke-width="18" fill="none"/>'
              f'<path d="M0 -330 C-20 -380 -60 -400 -80 -440 M0 -330 C10 -390 30 -410 50 -450 M0 -330 C-6 -400 -10 -430 -4 -470" stroke="#c98a45" stroke-width="6" fill="none"/></g>')
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{espiga}</svg>'

def svg_boiada():
    ceu = f'<rect width="1080" height="1000" fill="#c9622a"/><circle cx="540" cy="640" r="260" fill="{OURO}"/>'
    chao = f'<path d="M0 640 H1080 V1000 H0Z" fill="#2a1a10"/>'
    gado = "".join(_vaca(x, 650, k, "#2a1a10") for x, k in [(120, .8), (280, .65), (720, .7), (880, .9), (1000, .6)])
    cavaleiro = (f'<g transform="translate(470 650)" fill="#2a1a10"><ellipse cx="0" cy="-110" rx="100" ry="44"/><path d="M80 -130 C120 -190 150 -200 170 -180 L160 -140 C140 -130 120 -110 96 -100Z"/>'
                 f'<rect x="-80" y="-80" width="16" height="80"/><rect x="-50" y="-80" width="16" height="80"/><rect x="40" y="-80" width="16" height="80"/><rect x="70" y="-80" width="16" height="80"/>'
                 f'<path d="M-96 -120 C-130 -100 -140 -60 -130 -30" stroke="#2a1a10" stroke-width="12" fill="none"/>'
                 f'<path d="M-20 -150 C-30 -210 -10 -250 10 -260 L30 -250 C40 -210 30 -170 20 -150Z"/><circle cx="12" cy="-280" r="22"/>'
                 f'<ellipse cx="12" cy="-300" rx="50" ry="12"/><path d="M-6 -300 C-6 -330 30 -330 30 -300Z"/>'
                 f'<path d="M30 -240 C90 -260 120 -320 90 -360 C60 -390 10 -360 40 -320" stroke="#2a1a10" stroke-width="6" fill="none"/></g>')
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{ceu}{chao}{gado}{cavaleiro}</svg>'

def svg_horta_familia():
    casa = (f'<g transform="translate(800 470)"><path d="M-130 0 L0 -100 L130 0Z" fill="{BORDO}"/><rect x="-110" y="0" width="220" height="140" fill="{CREME}"/>'
            f'<rect x="-30" y="50" width="60" height="90" fill="#7a4a1e"/><rect x="-90" y="30" width="44" height="44" fill="#24414f"/><rect x="46" y="30" width="44" height="44" fill="#24414f"/></g>')
    morro = f'<path d="M0 520 C300 470 700 480 1080 560 V1000 H0Z" fill="#6f8f3a"/>'
    canteiros = "".join(f'<path d="M{-200+i*170} 1000 L{300+i*70} 640" stroke="#5a3416" stroke-width="60"/>' for i in range(9))
    couves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(120, 920, 34, "#3b6a36"), (260, 880, 30, "#4f8a3a"), (360, 820, 24, "#3b6a36"), (450, 760, 20, "#4f8a3a"), (520, 720, 16, "#3b6a36"),
                                                                                       (420, 950, 34, "#5fa046"), (540, 880, 28, "#3b6a36"), (620, 810, 22, "#5fa046"), (680, 760, 18, "#3b6a36"), (740, 960, 30, "#c9622a"), (790, 880, 24, "#c9622a"), (840, 810, 18, "#c9622a")])
    gente = _pessoa_chapeu(170, 760, 1.1, TINTA) + _pessoa_chapeu(290, 750, .95, TINTA, True) + \
            f'<g transform="translate(380 750) scale(.55)" fill="{TINTA}"><circle cx="0" cy="-208" r="26"/><path d="M-34 -180 C-40 -120 -36 -82 -28 -76 L28 -76 C36 -82 40 -120 34 -180 C20 -188 -20 -188 -34 -180Z"/><path d="M-24 -80 L-32 0 L-14 0 L-4 -66 L4 -66 L14 0 L32 0 L24 -80Z"/></g>'
    sol = f'<circle cx="200" cy="260" r="110" fill="{OURO}"/>'
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{sol}{morro}{casa}{canteiros}{couves}{gente}</svg>'

def svg_campo_limpo():
    galao = lambda x, y, k, c: (f'<g transform="translate({x} {y}) scale({k})"><path d="M-80 0 V-200 C-80 -230 -60 -250 -30 -250 H20 V-290 H60 V-250 C80 -250 80 -230 80 -200 V0Z" fill="{c}"/>'
                                f'<path d="M-40 -250 C-70 -300 0 -320 10 -260" stroke="{c}" stroke-width="16" fill="none"/><rect x="-50" y="-160" width="100" height="90" fill="#fff" opacity=".8"/>'
                                f'<path d="M-40 -110 h80 M-40 -90 h60" stroke="{TINTA}" stroke-width="5"/><path d="M-80 -200 V0" stroke="#000" stroke-width="10" opacity=".08"/></g>')
    import math
    seta = lambda a: (f'<g transform="rotate({a} 540 470)"><path d="M540 140 A330 330 0 0 1 826 305" fill="none" stroke="{OURO}" stroke-width="36"/>'
                      f'<path d="M846 260 L830 340 L770 300Z" fill="{OURO}"/></g>')
    return (f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{seta(0)}{seta(120)}{seta(240)}'
            f'{galao(440, 640, 1.2, "#e8e2d2")}{galao(640, 660, 1, "#2d6a8a")}<rect y="660" width="1080" height="340" fill="#3b5d38"/>'
            + "".join(f'<path d="M{x} 1000 l-10 -60 M{x} 1000 l10 -70" stroke="#6fb552" stroke-width="5"/>' for x in range(40, 1080, 70)) + '</svg>')

def svg_tres_mulheres():
    ceu = f'<rect width="1080" height="1000" fill="#c97b3a"/><circle cx="540" cy="520" r="230" fill="{OURO}"/>'
    cafezal = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>' for i, (y, w, h, c) in enumerate([(600, 70, 40, "#3b6a36"), (700, 90, 52, "#2f5a2c"), (820, 120, 66, "#24461f")]) for x in range(-40, 1140, int(w*1.7)))
    graos = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{BORDO}"/>' for x, y in [(110, 820), (130, 836), (380, 810), (395, 830), (700, 820), (720, 806), (960, 830), (520, 700), (250, 700), (880, 700)])
    gente = _pessoa_chapeu(380, 760, 1.3, "#2a1a10", True) + _pessoa_chapeu(560, 740, 1.45, "#2a1a10", True) + _pessoa_chapeu(730, 770, 1.2, "#2a1a10", True)
    balaio = f'<path d="M600 560 h90 l-12 60 h-66Z" fill="#7a4a1e"/>'
    fila = lambda y, w, h, c: "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>' for x in range(-40, 1140, int(w*1.7)))
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{ceu}{fila(600, 70, 40, "#3b6a36")}{fila(700, 90, 52, "#2f5a2c")}{gente}{fila(840, 120, 66, "#24461f")}{graos}<rect y="880" width="1080" height="120" fill="#24461f"/></svg>'

def svg_colheita():
    cesto = (f'<path d="M190 560 H890 L820 900 H260Z" fill="#8a5634"/>' + "".join(f'<path d="M{200+i*14} {560+i*34} H{880-i*14}" stroke="#6b3f22" stroke-width="8"/>' for i in range(10))
             + "".join(f'<path d="M{260+i*70} 560 L{300+i*56} 900" stroke="#6b3f22" stroke-width="6"/>' for i in range(10)))
    frutas = (f'<circle cx="330" cy="520" r="70" fill="#e98a1a"/><circle cx="460" cy="470" r="80" fill="#e98a1a"/><circle cx="350" cy="440" r="8" fill="#3b6a36"/>'
              f'<g transform="translate(640 380) rotate(30)"><path d="M0 -200 C-50 -190 -56 -60 -50 140 C-30 160 30 160 50 140 C56 -60 50 -190 0 -200Z" fill="#e8b400"/><path d="M-50 140 C-120 60 -140 -40 -170 -120 C-110 -50 -80 20 -20 120Z" fill="#4f8a3a"/></g>'
              f'<g transform="translate(790 500)">' + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{BORDO}"/>' for x, y in [(0, 0), (34, 10), (14, 34), (-20, 30), (48, -22), (-6, -32)]) + '</g>'
              f'<g transform="translate(250 600)" fill="#c9a04a">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="16" transform="rotate(-30 {x} {y})"/>' for x, y in [(0, -40), (30, -70), (60, -100), (-20, -90)]) + '</g>'
              f'<path d="M560 520 C560 420 600 380 640 360" stroke="#3b6a36" stroke-width="10" fill="none"/>')
    folhas = "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="24" fill="#3b6a36" transform="rotate({r} {x} {y})"/>' for x, y, r in [(220, 560, -20), (880, 560, 20), (560, 400, -60)])
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{folhas}{frutas}{cesto}</svg>'

def svg_tecnico():
    prancheta = (f'<g transform="translate(160 160) rotate(-6)"><rect x="0" y="0" width="420" height="560" rx="16" fill="#8a5634"/><rect x="30" y="50" width="360" height="480" fill="{CREME}"/>'
                 f'<rect x="140" y="-20" width="140" height="50" rx="10" fill="#9aa1a5"/>'
                 f'<text x="60" y="120" font-family="HN" font-weight="700" font-size="32" fill="{TINTA}">VISITA TÉCNICA</text>'
                 + "".join(f'<rect x="60" y="{170+i*70}" width="36" height="36" fill="none" stroke="{TINTA}" stroke-width="4"/><path d="M66 {186+i*70} l10 12 l20 -26" stroke="#2f7a3a" stroke-width="7" fill="none"/>'
                           f'<rect x="116" y="{178+i*70}" width="{w}" height="16" fill="{TINTA}" opacity=".35"/>' for i, w in enumerate([220, 180, 240, 160, 200])) + '</g>')
    sacola = (f'<g transform="translate(700 420)"><rect x="0" y="0" width="200" height="260" fill="#f6f1e2"/><path d="M0 0 h200 v30 h-200Z" fill="#9aa1a5"/>'
              f'<path d="M100 220 C60 160 70 100 100 60 C130 100 140 160 100 220Z" fill="#4f8a3a"/><path d="M100 220 V100" stroke="#2f5a2c" stroke-width="6"/>'
              f'<text x="100" y="250" text-anchor="middle" font-family="HN" font-weight="700" font-size="22" fill="{TINTA}">AMOSTRA</text></g>')
    bone = f'<g transform="translate(780 330)"><path d="M-110 0 C-110 -90 110 -90 110 0Z" fill="{OURO}"/><path d="M-110 0 H180 C160 26 -110 26 -110 0Z" fill="#8a6c22"/></g>'
    lupa = f'<g transform="translate(560 760)"><circle r="70" fill="#d6e6ee" fill-opacity=".4" stroke="{CREME}" stroke-width="18"/><path d="M50 50 L140 140" stroke="#5a3d22" stroke-width="30" stroke-linecap="round"/></g>'
    return f'<svg viewBox="0 0 1080 1000" width="1080" height="1000">{prancheta}{sacola}{bone}{lupa}</svg>'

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
 # ---------------------------------------------------------------- 2027, as datas que a FTG pediu em 16/12
 dict(id="e01", ano=2027, arq="08-03-dia-internacional-da-mulher", L="livre", data="8 de março", fundo=BORDO,
      html=f'<div class="desenho" style="top:120px">{svg_mulher_campo()}</div>'
           + '<div class="meio" style="top:1170px"><p class="kick">Dia Internacional da Mulher</p><h1 style="font-size:116px">Ela planta,<br>decide e<br>herda a terra.</h1><p class="msg">À mulher do agro, com o mesmo direito<br>na lida e na sucessão da família.</p></div>'),
 dict(id="e02", ano=2027, arq="28-03-pascoa", L="livre", data="28 de março", fundo=CREME, tinta=TINTA, claro=False,
      html=f'<div class="desenho" style="top:140px">{svg_pascoa()}</div>'
           + '<div class="meio cen" style="top:1190px"><p class="kick">Feliz Páscoa</p><h1 style="font-size:124px">O pão na mesa,<br>a família junta.</h1><p class="msg">Que a Páscoa renove a fé<br>e a esperança de cada casa.</p></div>'),
 dict(id="e03", ano=2027, arq="21-04-tiradentes", L="livre", data="21 de abril", fundo=VERDE,
      html='<div class="listras"></div><div class="fantasma" style="top:160px">21</div>'
           + f'<div class="desenho" style="top:520px">{svg_bandeira_minas(860)}</div>'
           + '<div class="meio" style="top:1230px"><p class="kick">Tiradentes · data magna de Minas</p><h1 style="font-size:116px">Liberdade<br>ainda que tardia.</h1><p class="msg">O lema da bandeira de Minas nasceu<br>com a Inconfidência Mineira.</p></div>'),
 dict(id="e04", ano=2027, arq="22-04-dia-da-terra", L="livre", data="22 de abril", fundo="#0f1d26",
      html='<div class="gotas"></div>' + f'<div class="desenho" style="top:200px">{svg_planeta_terra()}</div>'
           + '<div class="meio cen" style="top:1260px"><p class="kick">Dia da Terra</p><h1 style="font-size:116px">Um planeta,<br>muitas safras.</h1><p class="msg">Cuidar do chão de hoje<br>é garantir a colheita de amanhã.</p></div>'),
 dict(id="e05", ano=2027, arq="25-05-15-anos-do-codigo-florestal", L="livre", data="25 de maio", fundo=CREME, tinta=TINTA, claro=False,
      html=f'<div class="desenho" style="top:0">{svg_mata_ciliar()}</div><div class="numero" style="color:{BORDO};font-size:440px;top:1070px;left:auto;right:80px;text-align:right;width:520px">15</div>'
           + '<div class="selo-lei" style="top:840px;right:96px;background:#ebe3c8"><span>Lei nº 12.651<br><b>25 · 05 · 2012</b></span></div>'
           + '<div class="meio" style="top:1110px;right:500px"><p class="kick">Código Florestal</p><h1 class="m" style="font-size:88px">15 anos<br>da lei do<br>campo e<br>da mata.</h1></div>'
           + '<div class="meio" style="top:1590px"><p class="msg" style="margin-top:0;font-size:38px">APP, reserva legal e CAR<br>numa lei só, desde 2012.</p></div>'),
 dict(id="e06", ano=2027, arq="01-06-dia-mundial-do-leite", L="livre", data="1º de junho", fundo="#24414f",
      html=f'<div class="desenho" style="top:180px">{svg_latoes()}</div>'
           + '<div class="meio" style="top:1210px"><p class="kick">Dia Mundial do Leite</p><h1 style="font-size:116px">O dia começa<br>no curral.</h1><p class="msg">Ao produtor de leite do Triângulo,<br>que tira o sustento antes do sol nascer.</p></div>'),
 dict(id="e07", ano=2027, arq="16-07-dia-de-minas-gerais", L="livre", data="16 de julho", fundo="#3a2414",
      html=f'<div class="desenho" style="top:0">{svg_minas_montanhas()}</div>'
           + '<div class="meio" style="top:1110px"><p class="kick">Dia de Minas Gerais</p><h1 style="font-size:140px">Mineiro<br>com orgulho.</h1><p class="msg">Terra de montanha, de café<br>e de gente que trabalha.</p></div>'),
 dict(id="e08", ano=2027, arq="26-07-dia-dos-avos", L="livre", data="26 de julho", fundo="#2a2016",
      html=f'<div class="desenho" style="top:150px">{svg_arvore_familia()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia dos Avós</p><h1 style="font-size:104px">Quem planta hoje<br>deixa raiz<br>para os netos.</h1><p class="msg">Com carinho aos avós que guardam<br>a história da família.</p></div>'),
 dict(id="e09", ano=2027, arq="27-08-dia-do-corretor-de-imoveis", L="livre", data="27 de agosto", fundo="#1e2a1a",
      html=f'<div class="desenho" style="top:200px">{svg_placa_vende()}</div>'
           + f'<div class="anel" style="width:340px;height:340px;left:auto;right:80px;top:820px;z-index:3"><img src="{G}/img/chave-antiga-mao.jpg" style="object-position:center 40%"></div>'
           + '<div class="meio" style="top:1220px"><p class="kick">Dia do Corretor de Imóveis</p><h1 style="font-size:92px">Parceiro na compra<br>e na venda da terra.</h1><p class="msg">A quem aproxima comprador e vendedor<br>e cuida de cada detalhe do negócio.</p></div>'),
 dict(id="e10", ano=2027, arq="11-09-dia-nacional-do-cerrado", L="livre", data="11 de setembro", fundo="#3a2414",
      html=f'<div class="desenho" style="top:110px">{svg_cerrado()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia Nacional do Cerrado</p><h1 style="font-size:116px">Do Cerrado<br>Mineiro,<br>com orgulho.</h1><p class="msg">O bioma que é a nossa casa<br>e o nosso chão de trabalho.</p></div>'),
 dict(id="e11", ano=2027, arq="15-09-dia-do-cliente", L="livre", data="15 de setembro", fundo=VERDE,
      html='<div class="listras"></div>' + f'<div class="desenho" style="top:180px">{svg_carta_obrigado()}</div>'
           + '<div class="meio" style="top:1200px"><p class="kick">Dia do Cliente</p><h1 style="font-size:112px">Obrigado pela<br>confiança.</h1><p class="msg">Cada caso é uma história<br>que vocês dividiram com a gente.</p></div>'),
 dict(id="e12", ano=2027, arq="01-10-dia-internacional-do-cafe", L="livre", data="1º de outubro", fundo="#4a1c0b",
      html=f'<div class="desenho" style="top:170px">{svg_xicara()}</div><div class="desenho" style="top:120px;justify-content:flex-end;right:30px;left:auto">{ramo}</div>'
           + '<div class="meio" style="top:1200px"><p class="kick">Dia Internacional do Café</p><h1 style="font-size:116px">Do pé à xícara,<br>com sotaque<br>do Cerrado.</h1><p class="msg">Ao cafeicultor que leva<br>o café mineiro para o mundo.</p></div>'),
 # ---------------------------------------------------------------- 2027, o calendário do agro que a FTG mandou em 16/12
 dict(id="g01", ano=2027, arq="25-02-dia-do-agronegocio", L="livre", data="25 de fevereiro", fundo="#24414f",
      html=f'<div class="desenho" style="top:150px">{svg_cadeia_agro()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia do Agronegócio</p><h1 style="font-size:122px">Da porteira<br>ao porto.</h1><p class="msg">A quem planta, colhe, armazena,<br>transporta e vende o que o Brasil produz.</p></div>'),
 dict(id="g02", ano=2027, arq="20-03-dia-mundial-da-agricultura", L="livre", data="20 de março", fundo="#2a1d12",
      html=f'<div class="desenho" style="top:0">{svg_trator_aurora()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia Mundial da Agricultura</p><h1 style="font-size:122px">Cada safra<br>começa cedo.</h1><p class="msg">À agricultura que alimenta<br>o Brasil e o mundo.</p></div>'),
 dict(id="g03", ano=2027, arq="05-05-dia-do-campo", L="full", data="5 de maio", foto="../sede-serra-mg.jpg", foco="center 65%", veu="rgba(26,36,20,.95)",
      titulo="Dia do<br>Campo", msg="Onde a gente trabalha,<br>vive e cria raiz."),
 dict(id="g04", ano=2027, arq="13-05-dia-do-zootecnista", L="livre", data="13 de maio", fundo="#6c4d2e",
      html=f'<div class="desenho" style="top:150px">{svg_zootecnia()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia do Zootecnista</p><h1 style="font-size:112px">Ciência a serviço<br>do rebanho.</h1><p class="msg">A quem cuida da nutrição, do manejo<br>e da produtividade dos animais.</p></div>'),
 dict(id="g05", ano=2027, arq="24-05-dia-nacional-do-milho", L="livre", data="24 de maio", fundo=VERDE,
      html='<div class="listras"></div>' + f'<div class="desenho" style="top:150px">{svg_milho()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia Nacional do Milho</p><h1 style="font-size:100px">Grão que vira<br>ração, pão e festa.</h1><p class="msg">Ao produtor de milho, da safra<br>à segunda safra.</p></div>'),
 dict(id="g06", ano=2027, arq="15-07-dia-do-pecuarista", L="livre", data="15 de julho", fundo="#2a1a10",
      html=f'<div class="desenho" style="top:0">{svg_boiada()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia do Pecuarista</p><h1 style="font-size:122px">De sol a sol<br>com o rebanho.</h1><p class="msg">A quem conhece cada animal<br>pelo jeito de andar.</p></div>'),
 dict(id="g07", ano=2027, arq="25-07-dia-internacional-da-agricultura-familiar", L="livre", data="25 de julho", fundo="#24461f",
      html=f'<div class="desenho" style="top:150px">{svg_horta_familia()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia Internacional da Agricultura Familiar</p><h1 style="font-size:112px">A família que<br>planta junto.</h1><p class="msg">A quem tira da terra o sustento<br>e passa o ofício de geração em geração.</p></div>'),
 dict(id="g08", ano=2027, arq="18-08-dia-nacional-do-campo-limpo", L="livre", data="18 de agosto", fundo="#1e3322",
      html=f'<div class="desenho" style="top:150px">{svg_campo_limpo()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia Nacional do Campo Limpo</p><h1 style="font-size:112px">Embalagem vazia<br>tem destino certo.</h1><p class="msg">Lavar e devolver no ponto de recebimento<br>é obrigação de quem usa o produto.</p></div>'),
 dict(id="g09", ano=2027, arq="21-09-dia-do-fazendeiro", L="card", data="21 de setembro", src=G + "/img/casarao-fazenda-trator.jpg", fundo=MARROM, tinta=CREME, foco="center 60%",
      kick="Dia do Fazendeiro", titulo="A fazenda é casa,<br>trabalho e herança.", msg="A quem cuida dela pensando<br>nas próximas gerações."),
 dict(id="g10", ano=2027, arq="15-10-dia-internacional-das-mulheres-rurais", L="livre", data="15 de outubro", fundo="#7a3a1c",
      html=f'<div class="desenho" style="top:0">{svg_tres_mulheres()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia Internacional das Mulheres Rurais</p><h1 style="font-size:112px">Elas fazem<br>o campo andar.</h1><p class="msg">Às mulheres que produzem, gerem<br>e sustentam o campo.</p></div>'),
 dict(id="g11", ano=2027, arq="17-10-dia-da-agricultura", L="livre", data="17 de outubro", fundo=CREME, tinta=TINTA, claro=False,
      html=f'<div class="desenho" style="top:150px">{svg_colheita()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia da Agricultura</p><h1 style="font-size:104px">O que a terra dá,<br>a mesa agradece.</h1><p class="msg">Ao produtor que transforma chão<br>em alimento.</p></div>'),
 dict(id="g12", ano=2027, arq="05-11-dia-do-tecnico-agricola", L="livre", data="5 de novembro", fundo="#2f4a2a",
      html=f'<div class="desenho" style="top:150px">{svg_tecnico()}</div>'
           + '<div class="meio" style="top:1190px"><p class="kick">Dia do Técnico Agrícola</p><h1 style="font-size:92px">O conhecimento<br>que vai até a lavoura.</h1><p class="msg">A quem orienta o produtor<br>no dia a dia da fazenda.</p></div>'),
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
