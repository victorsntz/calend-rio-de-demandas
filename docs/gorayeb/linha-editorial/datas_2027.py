"""Datas comemorativas de 2027 que servem à FTG Advogados.

Pedido do Victor em 14/12/2026. Gera o PDF em calendario/saida/ com o
Chromium do Playwright, na identidade da FTG.

    python3 -I docs/gorayeb/linha-editorial/datas_2027.py

Critério: só data que conversa com agronegócio, previdenciário,
empresarial, com a cidade ou com o escritório. Ficaram de fora as que o
Victor cortou em 09/11 (Consciência Negra, Pessoa com Deficiência) e as
genéricas sem ponte com o feed.
"""
import datetime
import pathlib
import subprocess
import json

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
SAIDA = RAIZ / "calendario" / "saida" / "Datas_Comemorativas_FTG_2027.pdf"
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

# (data, nome, área, força, ângulo)
# força: "forte" = usar; "boa" = usar se a semana pedir
DATAS = [
    ("2027-01-24", "Dia do Aposentado e da Previdência Social", "Previdenciário", "forte",
     "Já está na agenda. Quem trabalhou a vida inteira na roça e o que conta pra aposentadoria."),
    ("2027-03-22", "Dia Mundial da Água", "Agronegócio", "boa",
     "Outorga de uso da água, poço e irrigação: o que o produtor precisa ter em dia."),
    ("2027-04-15", "Dia Nacional da Conservação do Solo", "Agronegócio", "forte",
     "Data de lei (Lei 7.876/1989). Reserva Legal, APP e o solo como patrimônio da fazenda."),
    ("2027-05-01", "Dia do Trabalhador", "Agronegócio", "boa",
     "Pelo lado do trabalhista rural: o que a lei garante a quem trabalha no campo."),
    ("2027-05-09", "Dia das Mães", "Previdenciário", "forte",
     "Salário-maternidade da trabalhadora rural. Tom de homenagem, informação na legenda."),
    ("2027-05-24", "Dia Nacional do Café", "Agronegócio", "forte",
     "Araguari é terra de café. Homenagem ao cafeicultor da região, abertura da colheita."),
    ("2027-05-25", "Dia do Trabalhador Rural", "Agronegócio", "forte",
     "Data de lei (Lei 4.338/1964). Emenda com o café do dia anterior: escolher um dos dois."),
    ("2027-06-05", "Dia Mundial do Meio Ambiente", "Agronegócio", "forte",
     "CAR, Reserva Legal e o produtor como quem mais preserva. Gancho pro bloco ambiental."),
    ("2027-07-03", "Dia Internacional do Cooperativismo", "Agronegócio", "forte",
     "Primeiro sábado de julho. Cooperado não é cliente: retoma o carrossel das cooperativas."),
    ("2027-07-28", "Dia do Agricultor", "Agronegócio", "forte",
     "Fecho que honra quem produz, como o Dia da Pecuária de 2026."),
    ("2027-08-08", "Dia dos Pais", "Empresarial", "forte",
     "Sucessão: o pai que construiu a fazenda e a conversa que precisa acontecer em vida."),
    ("2027-08-11", "Dia do Advogado", "Institucional", "forte",
     "A casa falando de si sem se vender: a equipe, os sócios, o que é advogar pro campo."),
    ("2027-08-28", "Aniversário de Araguari", "Institucional", "forte",
     "Feriado municipal. A cidade onde o escritório nasceu, há quase três décadas."),
    ("2027-09-09", "Dia do Médico Veterinário", "Agronegócio", "boa",
     "Parceiro da pecuária. Homenagem curta, sem tema jurídico forçado."),
    ("2027-09-21", "Dia da Árvore", "Agronegócio", "boa",
     "APP e mata ciliar, como no carrossel da Reserva Legal."),
    ("2027-09-22", "Dia do Contador", "Escritório", "forte",
     "Quem divide a mesa com o advogado no planejamento do produtor. Homenagem aos parceiros."),
    ("2027-09-30", "Dia da Secretária", "Escritório", "boa",
     "Para dentro: quem atende o produtor primeiro. Pede foto da equipe."),
    ("2027-10-01", "Dia Nacional do Idoso", "Previdenciário", "forte",
     "Direitos de quem envelheceu no campo: aposentadoria, revisão, BPC."),
    ("2027-10-05", "Dia da Micro e Pequena Empresa", "Empresarial", "boa",
     "A fazenda também é empresa: contratos, sociedade, organização patrimonial."),
    ("2027-10-12", "Dia do Engenheiro Agrônomo", "Agronegócio", "forte",
     "Parceiro do produtor no CAR, no georreferenciamento e no crédito rural."),
    ("2027-10-14", "Dia da Pecuária", "Agronegócio", "forte",
     "Repete a data que deu certo em 2026, com outro ângulo."),
    ("2027-10-16", "Dia Mundial da Alimentação", "Agronegócio", "boa",
     "Quem põe comida na mesa. Homenagem ao produtor."),
    ("2027-11-15", "Proclamação da República", "Institucional", "boa",
     "Feriado nacional. Saiu em 2026 e pode repetir o tom."),
    ("2027-11-30", "Estatuto da Terra, 63 anos", "Agronegócio", "forte",
     "A lei-base do direito agrário (Lei 4.504/1964). Saiu em 2026; em 2027, um ponto dela."),
    ("2027-12-05", "Dia Mundial do Solo", "Agronegócio", "boa",
     "Em 2026 ficou sem o ok da Dra. Elisa. Em 2027, só se ela aprovar."),
    ("2027-12-08", "Dia da Justiça", "Institucional", "boa",
     "Em 2026 ficou sem o ok da Dra. Elisa. Em 2027, só se ela aprovar."),
    ("2027-12-24", "Natal", "Institucional", "forte",
     "Mensagem da casa."),
    ("2027-12-31", "Virada de ano", "Institucional", "forte",
     "Mensagem da casa."),
]

FICARAM_FORA = [
    ("Consciência Negra (20/11) e Pessoa com Deficiência (03/12)", "cortadas pelo Victor em 09/11/2026."),
    ("Dia do Profissional da Contabilidade (25/04)", "duplica o Dia do Contador de 22/09, que é o mais conhecido."),
    ("Carnaval, Tiradentes, Independência", "feriados sem ponte com o feed."),
    ("Black Friday e datas de varejo", "escritório de advocacia não faz promoção (OAB)."),
]

COR_AREA = {"Agronegócio": "#b8943d", "Previdenciário": "#d4c9aa",
            "Empresarial": "#63260f", "Institucional": "#6c4d2e", "Escritório": "#6c4d2e"}


def html():
    fontes = (RAIZ / "fontes").as_uri()
    logo = (RAIZ / "assets" / "logo-horizontal-escuro.png").as_uri()
    por_mes = {}
    for d, nome, area, forca, angulo in DATAS:
        dt = datetime.date.fromisoformat(d)
        por_mes.setdefault(dt.month, []).append((dt, nome, area, forca, angulo))
    blocos = []
    for m in sorted(por_mes):
        linhas = []
        for dt, nome, area, forca, angulo in por_mes[m]:
            linhas.append(f"""
            <tr class="{forca}">
              <td class="data"><b>{dt.day:02d}/{dt.month:02d}</b><span>{DIAS[dt.weekday()]}</span></td>
              <td class="nome"><b>{nome}</b><span>{angulo}</span></td>
              <td class="area"><i style="background:{COR_AREA[area]}"></i>{area}</td>
              <td class="forca">{"usar" if forca == "forte" else "se couber"}</td>
            </tr>""")
        blocos.append(f"""<section><h2>{MESES[m-1].capitalize()}</h2>
          <table>{''.join(linhas)}</table></section>""")
    fora = "".join(f"<li><b>{a}</b>: {b}</li>" for a, b in FICARAM_FORA)
    n_forte = sum(1 for x in DATAS if x[3] == "forte")
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Datas comemorativas 2027</title>
<style>
@font-face{{font-family:Arvo;src:url({fontes}/arvo/Arvo-Bold.ttf);font-weight:700}}
@font-face{{font-family:Hel;src:url({fontes}/helvetica/HelveticaNeueLight.otf);font-weight:300}}
@font-face{{font-family:Hel;src:url({fontes}/helvetica/HelveticaNeueRoman.otf);font-weight:400}}
@font-face{{font-family:Hel;src:url({fontes}/helvetica/HelveticaNeueBold.otf);font-weight:700}}
@page{{size:A4;margin:16mm 15mm 16mm}}
*{{box-sizing:border-box}}
body{{font-family:Hel,Helvetica,Arial,sans-serif;font-weight:300;color:#1b2316;font-size:9.6pt;line-height:1.4;margin:0}}
header{{border-bottom:2px solid #b8943d;padding-bottom:10mm;margin-bottom:6mm}}
header img{{height:15mm;margin-bottom:8mm}}
.eyebrow{{font-weight:700;font-size:8pt;letter-spacing:.12em;text-transform:uppercase;color:#b8943d}}
h1{{font-family:Arvo,serif;font-weight:700;font-size:26pt;line-height:1.05;margin:2mm 0 4mm}}
.sub{{max-width:150mm}}
.legenda{{display:flex;gap:8mm;margin-top:4mm;font-size:8.4pt}}
.legenda i{{display:inline-block;width:8px;height:8px;margin-right:4px;vertical-align:middle}}
section{{break-inside:avoid;margin-bottom:4mm}}
h2{{font-family:Arvo,serif;font-weight:700;font-size:12pt;margin:5mm 0 1.5mm;color:#1b2316}}
table{{width:100%;border-collapse:collapse}}
td{{border-top:1px solid #d4c9aa;padding:2.2mm 2mm;vertical-align:top}}
td span{{display:block;font-size:8.4pt;color:#5a5a50}}
td.data{{width:20mm}} td.data b{{font-weight:700;font-size:10.5pt}}
td.nome b{{font-weight:700}}
td.area{{width:30mm;font-size:8.4pt}}
td.area i{{display:inline-block;width:8px;height:8px;margin-right:5px}}
td.forca{{width:18mm;font-size:8.4pt;font-weight:700;text-align:right}}
tr.boa td.forca{{font-weight:400;color:#8a8a7c}}
tr.boa td.nome b{{font-weight:400}}
.fora{{margin-top:8mm;border-top:2px solid #b8943d;padding-top:4mm;break-inside:avoid}}
.fora ul{{padding-left:4mm;margin:2mm 0}}
.fora li{{margin-bottom:1.5mm}}
footer{{margin-top:6mm;font-size:8pt;color:#8a8a7c}}
</style></head><body>
<header>
  <img src="{logo}" alt="FTG Advogados">
  <div class="eyebrow">Linha editorial · Instagram</div>
  <h1>Datas comemorativas<br>de 2027</h1>
  <p class="sub">{len(DATAS)} datas que conversam com o agronegócio, o previdenciário, o empresarial,
  com Araguari ou com o escritório. {n_forte} são pra usar; as outras entram se a semana pedir.
  Toda data comemorativa passa pela aprovação da Dra. Elisa antes de entrar na agenda.</p>
  <div class="legenda">
    <span><i style="background:#b8943d"></i>Agronegócio</span>
    <span><i style="background:#d4c9aa"></i>Previdenciário</span>
    <span><i style="background:#63260f"></i>Empresarial</span>
    <span><i style="background:#6c4d2e"></i>Institucional e escritório</span>
  </div>
</header>
{''.join(blocos)}
<div class="fora">
  <h2>O que ficou de fora</h2>
  <ul>{fora}</ul>
</div>
<footer>Preparado pela agência Fortunato · {datetime.date.today().strftime('%d/%m/%Y')}</footer>
</body></html>"""


def main():
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    tmp = SAIDA.with_suffix(".html")
    tmp.write_text(html(), encoding="utf-8")
    js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto({json.dumps(tmp.as_uri())}, {{ waitUntil: 'load' }});
  await p.pdf({{ path: {json.dumps(str(SAIDA))}, format: 'A4', printBackground: true,
    margin: {{ top: '16mm', bottom: '16mm', left: '15mm', right: '15mm' }} }});
  await b.close();
}})();"""
    subprocess.run(["node", "-e", js], check=True, cwd="/home/user")
    tmp.unlink()
    print(SAIDA)


if __name__ == "__main__":
    main()
