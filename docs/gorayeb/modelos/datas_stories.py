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
<div class="meio" style="top:{d.get("ytexto", 1130)}px"><p class="kick">{d["kick"]}</p><h1 class="m">{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe(claro)}</div>'''

def L_circulo(d):
    fundo = d.get("fundo", BORDO)
    return f'''<div class="s esc" id="{d["id"]}" style="background:{fundo}">
<div class="topo">{chip(d["data"], "creme")}</div>
<div class="anel"><img src="{IMG}{d["foto"]}" style="object-position:{d.get("foco", "center")}"></div>
<div class="meio cen" style="top:1080px"><h1 class="m">{d["titulo"]}</h1><p class="msg">{d["msg"]}</p></div>{pe()}</div>'''

def L_moldura(d):
    src = d.get("src") or IMG + d["foto"]
    return f'''<div class="s esc" id="{d["id"]}"><img class="cheia" src="{src}" style="object-position:{d.get("foco", "center")};filter:brightness(.82) saturate(.9)">
<div class="borda"></div>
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

L = dict(full=L_full, card=L_card, circulo=L_circulo, moldura=L_moldura, split=L_split, numero=L_numero, ilustra=L_ilustra)

pino, ramo = svg_pino_cafe()

DATAS = [
 # ---------------------------------------------------------------- 2026
 dict(id="n26", ano=2026, arq="24-12-natal", L="ilustra", data="24 de dezembro", svg=svg_estrela(), listras=True, centro=True, ydes=260, ytexto=1060, h1="font-size:150px",
      kick="Natal", titulo="Feliz Natal", msg="Que a mesa cheia e a família reunida<br>sejam a melhor colheita do ano."),
 dict(id="v26", ano=2026, arq="31-12-ano-novo", L="ilustra", data="31 de dezembro", fundo="#0d120b", svg=svg_fogos(), ydes=250, centro=True, ytexto=1000,
      kick="Feliz ano novo", titulo="2027", h1="font-size:300px;color:#b8943d;letter-spacing:-.06em", msg="Que venha um ano de boa safra.<br>Obrigado pela confiança em 2026."),
 # ---------------------------------------------------------------- 2027
 dict(id="d01", ano=2027, arq="24-01-dia-do-aposentado", L="ilustra", data="24 de janeiro", fundo=CREME, tinta=TINTA, svg=svg_chapeu_gancho(), ydes=250,
      kick="Dia do Aposentado", titulo="O chapéu pendurado<br>conta uma história.", msg="Uma vida inteira de trabalho<br>merece descanso com dignidade."),
 dict(id="d02", ano=2027, arq="22-03-dia-mundial-da-agua", L="card", data="22 de março", foto="agua.jpg", fundo="#1f3b4a", tinta=CREME, foco="center",
      kick="Dia Mundial da Água", titulo="Cuidar da água<br>é cuidar da safra.", msg="Uso consciente hoje, lavoura viva amanhã."),
 dict(id="d03", ano=2027, arq="15-04-dia-da-conservacao-do-solo", L="circulo", data="15 de abril", foto="solo-maos.jpg", fundo="#7a3b1c",
      titulo="Dia Nacional da<br>Conservação do Solo", msg="A terra bem cuidada<br>é a herança que mais rende."),
 dict(id="d04", ano=2027, arq="01-05-dia-do-trabalhador", L="split", data="1º de maio", foto="trabalhador.jpg", fundo="#2a1a10", foco="center 40%",
      titulo="Dia do<br>Trabalhador", msg="A quem acorda antes do sol<br>e faz o país andar, nossa homenagem."),
 dict(id="d05", ano=2027, arq="09-05-dia-das-maes", L="card", data="9 de maio", foto="mae-bebe-costas-pasto.jpg", foco="center 55%", fundo=CREME, tinta=TINTA, cart="height:900px", ytexto=1230,
      kick="Com carinho", titulo="Feliz Dia das Mães", msg="Às mães que dividem o dia<br>entre a lida e a família."),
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
 dict(id="d11", ano=2027, arq="08-08-dia-dos-pais", L="ilustra", data="8 de agosto", fundo=VERDE, svg=svg_dois_chapeus(), listras=True, ydes=420,
      kick="Feliz Dia dos Pais", titulo="O exemplo passa<br>de pai pra filho.", msg="Ao pai que ensinou o valor da terra<br>com o próprio trabalho."),
 dict(id="d12", ano=2027, arq="11-08-dia-do-advogado", L="card", data="11 de agosto", src=EQ + "socios-4.jpg", fundo=CREME, tinta=TINTA, foco="center", cart="top:300px;height:490px", ytexto=930,
      kick="Dia do Advogado", titulo="Advogar para<br>quem produz.", msg="A todos os advogados e advogadas,<br>nossa homenagem."),
 dict(id="d13", ano=2027, arq="28-08-aniversario-de-araguari", L="ilustra", data="28 de agosto", fundo=VERDE, svg=f'<div class="duo">{pino}{ramo}</div>', ydes=230,
      kick="Feliz aniversário", titulo="Araguari", h1="font-size:150px", msg="A cidade que é a nossa casa.<br>Parabéns a quem vive e trabalha aqui."),
 dict(id="d14", ano=2027, arq="09-09-dia-do-medico-veterinario", L="circulo", data="9 de setembro", foto="veterinario.jpg", fundo="#2f4a2a", foco="center 60%",
      titulo="Dia do Médico<br>Veterinário", msg="Ao parceiro que cuida<br>da saúde do rebanho."),
 dict(id="d15", ano=2027, arq="21-09-dia-da-arvore", L="full", data="21 de setembro", foto="ipe.jpg", foco="center", veu="rgba(18,30,22,.94)",
      titulo="Dia da<br>Árvore", msg="Quem planta uma árvore<br>pensa nas próximas gerações."),
 dict(id="d16", ano=2027, arq="22-09-dia-do-contador", L="ilustra", data="22 de setembro", fundo=CREME, tinta=TINTA, svg=svg_calculadora(), ydes=230,
      kick="Dia do Contador", titulo="Parceiro de mesa<br>no planejamento.", msg="A quem divide com a gente<br>o cuidado com o patrimônio do produtor."),
 dict(id="d17", ano=2027, arq="30-09-dia-da-secretaria", L="card", data="30 de setembro", src=EQ + "c_janaina.jpg", fundo=BORDO, tinta=CREME, foco="center 30%",
      kick="Dia da Secretária", titulo="A primeira voz<br>de quem nos procura.", msg="Obrigado, Janaina, pelo cuidado<br>com cada pessoa que atendemos."),
 dict(id="d18", ano=2027, arq="01-10-dia-nacional-do-idoso", L="moldura", data="1º de outubro", foto="idoso.jpg", foco="center",
      titulo="Dia Nacional do Idoso", msg="Respeito a quem construiu<br>o campo que temos hoje."),
 dict(id="d19", ano=2027, arq="05-10-dia-da-micro-e-pequena-empresa", L="ilustra", data="5 de outubro", fundo="#2a2016", svg=svg_barras(), ydes=300,
      kick="Dia da Micro e Pequena Empresa", titulo="Todo grande negócio<br>começou pequeno.", msg="A quem empreende no campo e na cidade."),
 dict(id="d20", ano=2027, arq="12-10-dia-do-engenheiro-agronomo", L="full", data="12 de outubro", foto="agronomo.jpg", foco="center 40%",
      titulo="Dia do Engenheiro<br>Agrônomo", msg="Ciência e campo, lado a lado<br>com o produtor."),
 dict(id="d21", ano=2027, arq="14-10-dia-da-pecuaria", L="split", data="14 de outubro", foto="nelore-pasto-serra.jpg", fundo="#3a2a18", foco="center 60%",
      titulo="Dia da<br>Pecuária", msg="Ao pecuarista que cuida<br>do rebanho de sol a sol."),
 dict(id="d22", ano=2027, arq="16-10-dia-mundial-da-alimentacao", L="card", data="16 de outubro", foto="alimentacao.jpg", fundo=CREME, tinta=TINTA, foco="center 60%",
      kick="Dia Mundial da Alimentação", titulo="O alimento<br>nasce no campo.", msg="Obrigado a quem põe<br>comida na mesa do Brasil."),
 dict(id="d23", ano=2027, arq="15-11-proclamacao-da-republica", L="numero", data="15 de novembro", numero="15", fundo=VERDE, tinta=CREME, destaque=OURO, num="font-size:700px;top:330px",
      extra=f'<div class="desenho" style="top:150px">{svg_estrelas()}</div>', ytexto=1180,
      kick="Proclamação da República", titulo="As instituições<br>que nos protegem.", msg="São elas que garantem<br>os direitos de cada cidadão."),
 dict(id="d24", ano=2027, arq="30-11-estatuto-da-terra-63-anos", L="numero", data="30 de novembro", numero="63", fundo=CREME, tinta=TINTA, destaque=BORDO, num="font-size:720px;top:260px", ytexto=1080,
      kick="Estatuto da Terra", titulo="63 anos da lei-base<br>do direito agrário.", msg="Lei 4.504, de 30 de novembro de 1964."),
 dict(id="d25", ano=2027, arq="05-12-dia-mundial-do-solo", L="full", data="5 de dezembro", foto="solo-vermelho.jpg", foco="center", veu="rgba(60,20,8,.94)",
      titulo="Dia Mundial<br>do Solo", msg="Solo vivo, fazenda viva."),
 dict(id="d26", ano=2027, arq="08-12-dia-da-justica", L="moldura", data="8 de dezembro", foto="justica-223.jpg", foco="center 45%",
      titulo="Dia da Justiça", msg="A justiça começa no respeito<br>a cada direito."),
 dict(id="n27", ano=2027, arq="24-12-natal", L="ilustra", data="24 de dezembro", fundo=CREME, tinta=TINTA, svg=svg_arvore(), ydes=230, centro=True, ytexto=1100, h1="font-size:150px",
      kick="Natal", titulo="Feliz Natal", msg="Que a família reunida seja<br>o melhor presente do ano."),
 dict(id="v27", ano=2027, arq="31-12-ano-novo", L="ilustra", data="31 de dezembro", fundo=VERDE, svg=svg_sol(), ydes=360, centro=True, ytexto=960, h1="font-size:260px;color:#b8943d",
      kick="Feliz ano novo", titulo="2028", msg="Que o novo ano nasça<br>com boas safras e boas notícias."),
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
