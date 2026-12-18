"""As 20 perguntas sobre reforma tributária no agronegócio, para o blog da FTG.

Pedido do Victor em 14/12/2026: um artigo por pergunta, com a pergunta no
título e a resposta na primeira frase, pra aparecer quando o produtor
pesquisar.

De onde saem as perguntas: o autocompletar do Google (pt-BR, Brasil),
coletado em 14/12/2026 com 66 buscas-semente. O que o Google sugere é o que
mais gente digita; a nota de cada pergunta soma as posições em que as
variações dela apareceram (1º lugar vale 10, 2º vale 9, e assim por diante).
É sinal de demanda, não volume de busca. Os dados brutos ficam em
blog/dados/autocomplete-google-2026-12-14.json.

    python3 -I docs/gorayeb/blog/perguntas_reforma_tributaria.py
"""
import datetime
import json
import pathlib
import subprocess

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
SAIDA = RAIZ / "calendario" / "saida" / "Blog_FTG_20_perguntas_reforma_tributaria.pdf"

# (pergunta, nota, como o produtor digita, o que o artigo precisa responder)
PERGUNTAS = [
    ("Como fica o produtor rural pessoa física na reforma tributária?", 154,
     "reforma tributária produtor rural pessoa física · ibs cbs produtor rural pessoa física",
     "A pergunta número um, de longe. Responde na primeira frase: até R$ 3,6 milhões de receita por ano, "
     "o produtor pessoa física pode ficar fora do IBS e da CBS; acima disso, passa a recolher. Depois, a transição."),
    ("O que muda com a reforma tributária para o produtor rural?", 138,
     "o que muda na reforma tributária para produtor rural · como fica a reforma tributária para o produtor rural",
     "O artigo-mapa, que linka pros outros 19. Cinco tributos viram dois (CBS e IBS) mais o Imposto Seletivo, "
     "com redução para produtos agropecuários e insumos, e o calendário até 2033."),
    ("O que muda para o produtor rural em 2026?", 82,
     "reforma tributária produtor rural 2026 · reforma tributária 2026 o que muda para o produtor rural",
     "2026 é o ano de teste: CBS e IBS aparecem na nota com alíquotas simbólicas. O que o produtor precisa "
     "fazer agora para não ser pego de surpresa em 2027."),
    ("Produtor rural vai pagar IBS e CBS?", 81,
     "produtor rural vai pagar ibs e cbs · produtor rural pessoa física vai pagar ibs e cbs",
     "Depende do faturamento e da escolha. Mostrar os dois caminhos, contribuinte e não contribuinte, "
     "com um exemplo de conta simples."),
    ("Quando o produtor rural é contribuinte do IBS e da CBS?", 69,
     "produtor rural é contribuinte do ibs e cbs · quando o produtor rural é contribuinte · obrigatoriedade",
     "Os gatilhos: passar do limite de receita ou optar por ser contribuinte. Por que às vezes vale "
     "optar mesmo sem ser obrigado (crédito e preço de venda)."),
    ("Produtor rural precisa abrir CNPJ com a reforma tributária?", 46,
     "reforma tributária produtor rural cnpj · cnpj produtor rural pessoa física reforma tributária",
     "O que a lei exige de cadastro e quando abrir CNPJ faz sentido. Ponto sensível: conferir na "
     "LC 214/2025 antes de escrever, porque há muita informação errada circulando."),
    ("Como fica a cesta básica na reforma tributária?", 40,
     "reforma tributária cesta básica · reforma tributária cesta básica quando entra em vigor",
     "Cesta Básica Nacional com alíquota zero e outros alimentos com redução. O que isso muda para quem "
     "produz o que vai na cesta."),
    ("O que muda na nota fiscal do produtor rural?", 25,
     "nota fiscal produtor rural reforma tributária · cst ibs cbs produtor rural · produtor rural precisa destacar ibs e cbs",
     "Os campos novos de IBS e CBS na nota e quem precisa preenchê-los. Bom artigo pra dividir com o "
     "contador do cliente."),
    ("O Imposto Seletivo vai pegar o agronegócio?", 19,
     "imposto seletivo agronegócio · imposto seletivo agrotóxicos",
     "O que o Imposto Seletivo é (bens que fazem mal à saúde ou ao meio ambiente) e o que a lei decidiu "
     "sobre insumos agrícolas. Conferir a lista final antes de publicar."),
    ("Como fica a pecuária na reforma tributária?", 16,
     "reforma tributária pecuária · reforma tributária agropecuária",
     "Animais vivos, carne e insumos da pecuária: o que tem redução, o que entrou na cesta básica. "
     "Conferir os anexos da LC 214/2025."),
    ("O que muda nos insumos agropecuários com a reforma tributária?", 11,
     "reforma tributária insumos agropecuários",
     "Redução nas alíquotas dos insumos listados em lei e o diferimento quando eles são vendidos a "
     "produtor contribuinte. Efeito no custo da safra."),
    ("Qual a alíquota de IBS e CBS para o produtor rural?", 10,
     "alíquota ibs e cbs produtor rural · tabela ibs e cbs produtor rural",
     "A alíquota padrão ainda não está fixada; o que já se sabe é a redução para produtos agropecuários "
     "e a alíquota zero para a cesta básica. Não cravar número sem fonte."),
    ("Como funciona o crédito presumido para quem compra do produtor rural?", 10,
     "crédito presumido produtor rural reforma tributária",
     "Quem compra de produtor não contribuinte (agroindústria, cooperativa, cerealista) pode tomar "
     "crédito presumido. Por que isso mexe no preço que o produtor recebe."),
    ("Como funciona o split payment para o produtor rural?", 10,
     "split payment produtor rural",
     "O imposto separado na hora do pagamento e o efeito no caixa de quem é contribuinte."),
    ("O Funrural acaba com a reforma tributária?", 10,
     "funrural reforma tributária",
     "Não: o Funrural é contribuição previdenciária e fica fora da reforma do consumo. Resposta curta, "
     "artigo curto, alta chance de ranquear."),
    ("Holding rural ainda vale a pena com a reforma tributária?", 10,
     "holding rural reforma tributária",
     "A reforma do consumo não muda a lógica da holding, mas a Emenda 132 tornou o ITCMD progressivo "
     "obrigatório, e Minas discute projeto. Ponte direta com o bloco de sucessão do feed."),
    ("Como fica o café na reforma tributária?", 10,
     "reforma tributária café",
     "Araguari é terra de café. O café vendido pelo produtor e o que vai pra mesa. Conferir anexos "
     "antes de escrever. Casa com o Dia Nacional do Café, 24/05."),
    ("Produtor rural vai pagar CBS em 2027?", 9,
     "produtor rural vai pagar cbs em 2027",
     "Se for contribuinte, sim: em 2027 a CBS entra de vez e PIS e Cofins acabam. Quem é não "
     "contribuinte segue fora."),
    ("Quem pode ser produtor rural não contribuinte do IBS e da CBS?", 7,
     "produtor rural não contribuinte do ibs e da cbs · limite ibs e cbs produtor rural",
     "O limite de R$ 3,6 milhões, corrigido todo ano, como se conta a receita e o que o produtor perde "
     "ao ficar fora (crédito)."),
    ("O que é o diferimento de IBS e CBS no agro?", 5,
     "diferimento ibs e cbs produtor rural",
     "O imposto do insumo passa pra etapa seguinte. Quem se beneficia e quando. Pergunta técnica, "
     "puxa contador e produtor maior."),
]

def faixa(n):
    return "alta" if n >= 60 else ("média" if n >= 20 else "nicho")


def html():
    fontes = (RAIZ / "fontes").as_uri()
    logo = (RAIZ / "assets" / "logo-horizontal-escuro.png").as_uri()
    hoje = datetime.date.today().strftime("%d/%m/%Y")
    maior = max(p[1] for p in PERGUNTAS)
    itens = []
    for i, (q, n, busca, resp) in enumerate(PERGUNTAS, 1):
        w = max(4, round(n / maior * 100))
        itens.append(f"""
        <article class="{faixa(n).replace('é', 'e')}">
          <div class="num">{i:02d}</div>
          <div class="corpo">
            <h3>{q}</h3>
            <div class="barra"><i style="width:{w}%"></i><span>{faixa(n)} · {n}</span></div>
            <p class="busca">Como digitam: {busca}</p>
            <p>{resp}</p>
          </div>
        </article>""")
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Blog FTG: reforma tributária no agronegócio</title>
<style>
@font-face{{font-family:Arvo;src:url({fontes}/arvo/Arvo-Bold.ttf);font-weight:700}}
@font-face{{font-family:Hel;src:url({fontes}/helvetica/HelveticaNeueLight.otf);font-weight:300}}
@font-face{{font-family:Hel;src:url({fontes}/helvetica/HelveticaNeueRoman.otf);font-weight:400}}
@font-face{{font-family:Hel;src:url({fontes}/helvetica/HelveticaNeueBold.otf);font-weight:700}}
*{{box-sizing:border-box}}
body{{font-family:Hel,Helvetica,Arial,sans-serif;font-weight:300;color:#1b2316;font-size:9.5pt;line-height:1.42;margin:0}}
header{{border-bottom:2px solid #b8943d;padding-bottom:7mm;margin-bottom:5mm}}
header img{{height:14mm;margin-bottom:7mm}}
.eyebrow{{font-weight:700;font-size:8pt;letter-spacing:.12em;text-transform:uppercase;color:#b8943d}}
h1{{font-family:Arvo,serif;font-weight:700;font-size:24pt;line-height:1.08;margin:2mm 0 4mm}}
h2{{font-family:Arvo,serif;font-weight:700;font-size:12pt;margin:0 0 2mm}}
.sub{{max-width:160mm;margin:0 0 3mm}}
.caixa{{background:#f3eedf;padding:4mm 5mm;margin:4mm 0 6mm;break-inside:avoid}}
.caixa p{{margin:0 0 2mm}}
.caixa ol{{margin:1mm 0 0;padding-left:5mm}}
.caixa li{{margin-bottom:1mm}}
article{{display:flex;gap:4mm;border-top:1px solid #d4c9aa;padding:3mm 0;break-inside:avoid}}
.num{{font-family:Arvo,serif;font-weight:700;font-size:16pt;color:#b8943d;width:11mm;flex:none}}
h3{{font-weight:700;font-size:11pt;margin:0 0 1.5mm}}
.barra{{display:flex;align-items:center;gap:3mm;margin-bottom:1.5mm}}
.barra i{{display:block;height:3px;background:#b8943d}}
.media .barra i{{background:#6c4d2e}} .nicho .barra i{{background:#d4c9aa}}
.barra span{{font-size:7.6pt;text-transform:uppercase;letter-spacing:.08em;color:#6c4d2e;white-space:nowrap}}
p{{margin:0 0 1mm}}
.busca{{font-size:8.2pt;color:#6f6f62}}
.fim{{margin-top:6mm;border-top:2px solid #b8943d;padding-top:4mm;break-inside:avoid}}
.fim ul{{padding-left:4mm;margin:1mm 0}} .fim li{{margin-bottom:1.2mm}}
footer{{margin-top:5mm;font-size:8pt;color:#8a8a7c}}
</style></head><body>
<header>
  <img src="{logo}" alt="FTG Advogados">
  <div class="eyebrow">Blog · estratégia de conteúdo</div>
  <h1>Reforma tributária no agronegócio:<br>as 20 perguntas que o produtor faz no Google</h1>
  <p class="sub">Um artigo por pergunta. O título é a pergunta, do jeito que o produtor digita, e a
  primeira frase já responde. Quem pesquisar encontra a FTG respondendo.</p>
</header>

<div class="caixa">
  <h2>De onde vêm as perguntas</h2>
  <p>Do autocompletar do Google no Brasil, coletado em {hoje}. Fizemos 66 buscas com os termos que o
  produtor usa (reforma tributária, produtor rural, IBS, CBS, agro, Funrural, cesta básica, insumos,
  holding, café, pecuária) e anotamos o que o Google sugere, e em que posição. O Google sugere o que
  mais gente digita.</p>
  <p><b>A nota não é volume de busca.</b> Ela soma as posições em que cada pergunta apareceu e serve pra
  ordenar a fila. Pra ter o número de buscas por mês, o próximo passo é passar a lista no Planejador
  de Palavras-chave do Google Ads e, depois de publicar, acompanhar no Search Console.</p>
  <p><b>Três coisas a lista já mostra:</b></p>
  <ol>
    <li>O produtor pessoa física domina a busca. A dúvida é se ele vai pagar ou não.</li>
    <li>2026 aparece muito: a urgência é agora, no ano de teste.</li>
    <li>Ninguém pesquisa "reforma tributária e agronegócio, reflexões". Pesquisa "vou pagar?". O artigo responde isso.</li>
  </ol>
</div>

{''.join(itens)}

<div class="fim">
  <h2>Como escrever cada artigo</h2>
  <ul>
    <li><b>Título igual à pergunta.</b> Sem trocadilho. A primeira frase responde, o resto explica.</li>
    <li><b>Começar pelas cinco de demanda alta.</b> A 02 vira o artigo-mapa e linka pras outras.</li>
    <li><b>Fonte em todo número e prazo.</b> A Lei Complementar 214/2025 é a base. As perguntas 06, 09, 10 e 17 pedem
    conferência na lei antes de escrever, porque a internet está cheia de resposta errada sobre elas.</li>
    <li><b>Linguagem de quem está na porteira.</b> "Quem vende até R$ 3,6 milhões por ano", não "contribuinte com receita bruta inferior ao limite".</li>
    <li><b>Limites da OAB:</b> informativo, sem promessa de resultado e sem caso de cliente. A Dra. Elisa aprova antes de publicar.</li>
    <li><b>Cada artigo vira post.</b> A pergunta já é a capa do carrossel; o artigo é o link da legenda.</li>
  </ul>
  <h2 style="margin-top:4mm">O que ficou de fora</h2>
  <ul>
    <li>Cursos, palestras e livros sobre o tema: aparecem no Google, mas quem busca isso não é cliente.</li>
    <li>Cooperativas: tema forte pro escritório, mas não apareceu nas sugestões. Pode entrar como bônus.</li>
  </ul>
</div>
<footer>Preparado pela agência Fortunato · {hoje} · dados brutos em blog/dados/autocomplete-google-2026-12-14.json</footer>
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
