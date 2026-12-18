# Formato 01 — carrossel Gorayeb

O formato padrão. Quando o Victor pede **"tema X no formato 01"**, é isto aqui,
sem precisar repetir nada.

## A regra curta

5 a 10 slides, 1080 × 1350. Abre em capa de foto no grid de quatro faixas, fecha
em foto com a logo. No meio, pelo menos uma figura: gráfico, tabela, mapa ou
número grande. Tudo alinhado à esquerda. Sem assinatura escrita, em lugar nenhum.

## Decisões fechadas com o Victor

Cada uma veio de um pedido dele na revisão. Não voltar atrás sem ele mandar.

| Ponto | Regra |
| --- | --- |
| **Logo** | Só na **capa** e no **último slide**. Nunca no miolo. |
| **Assinatura** | "Do agro, pelo agro." **não entra em lugar nenhum**: nem na arte, nem na legenda do post. |
| **Alinhamento** | **Tudo à esquerda**, por padrão. Inclusive o fecho. O único centro que sobra é o número dentro do donut, que é composição do gráfico. |
| **@ftgadvogados_** | Topo, à esquerda, alinhado com o resto. Com folga de 46 px abaixo. |
| **Marca d'água** | A chapa do `corpo-foto` fica em **cor sólida**. A marca ao fundo só entra se for pedida. |
| **Listras** | Textura, não padrão. Na escala do arquivo oficial: período de 188 px (escuro 43, claro 15, escuro 44, claro 86), contraste igual de ponta a ponta. Nunca em todo slide do carrossel. |
| **Viúvas** | Palavra sozinha fechando linha **não passa**. O render costura sozinho; se ainda ficar feia, encurtar a frase. |
| **Respiro** | Corpo em 34 px, entrelinha 1,58, medida de 19 caracteres. Nada espremido. Todo slide de figura leva folga entre o título e o desenho. |
| **Fecho** | Honra quem faz, não vende serviço. A chamada pede marcação, que puxa mais comentário que pergunta. |
| **Título de chapa** | Uma linha só, no `corpo-foto`. O `\n` no JSON marca onde começa o itálico, não quebra linha. Se não couber, encurtar o título. |
| **Tamanho** | 5 a 7 slides no padrão. Até 10 quando a pauta é técnica e pede texto corrido, como mudança de lei. |
| **Véu sobre foto** | O `foto-texto` leva véu próprio, mais fechado na faixa do meio. O véu padrão fecha só no pé e deixa o parágrafo brigando com a imagem. |
| **Rosto em foto de banco** | Close de gente identificável não entra. Foto de Pinterest com rosto reconhecível em post comercial é risco sem retorno. Multidão de longe, de costas ou em contraluz, pode. |
| **"Agro"** | **Nunca abreviado.** Sempre **Agronegócio**, na arte e na legenda. Regra da Dra. Elisa, 21/10. |
| **"Agrário" e "Agronegócio"** | Não listar os dois juntos: pra cliente são a mesma coisa. O termo da casa é **Direito do Agronegócio**. Regra da Dra. Elisa, 21/10. |
| **"Conta ponto"** | Fora. Diferencial de vaga vai sob o rótulo **Desejável**. Regra da Dra. Elisa, 21/10. |
| **Tela vazia** | Não passa. Se o conteúdo ocupa só o alto, o desenho cresce ou o bloco centraliza: `cifra` com `escala: "gigante"` e `centro: true`; em `itens` a lista vai pro meio do espaço. Pedido do Victor em 06/11. |
| **Texto pregado** | Título em caixa alta com entrelinha 1.12, pílulas com vão de 30 px. Acento não encosta na linha de cima. Pedido do Victor em 06/11. |
| **Rosto** | Degradê, véu ou texto não passam por cima de rosto. Foto de pessoa entra onde o rosto fica limpo, e o escurecimento fica antes dele. Pedido do Victor em 06/11. |
| **Nova IDV** | `"idv": 2` no topo do JSON. Helvetica Bold em caixa baixa nos títulos, etiqueta pequena dourada, grão de filme, listras só quando a tela pede. Aprovada pelo Victor em 06/11. |
| **Barra de progresso** | **Não usar.** Existe no template (`progresso: true`), mas ficou de fora por decisão do Victor. |

## Notas de fonte

Pedido da Dra. Elisa, por meio do Victor, em 16/11/2026. **Toda peça sobe com um
arquivo de notas de fonte**, além da legenda. Serve pra amparar o escritório: se
alguém questionar uma informação, a resposta está no arquivo, não na memória de
quem escreveu.

Campo `notas` no JSON da peça, uma linha por informação. Cada linha traz:

1. **A informação**, na forma como ela aparece na peça.
2. **A fonte**, com artigo e inciso quando for lei.
3. **A data de publicação da fonte.** Não é a data em que a gente consultou, é a
   data em que aquilo foi publicado. Se a redação atual veio de uma lei posterior,
   é a data dessa lei que vale, e vale dizer as duas.
4. **O link**, quando houver.

O `empacota.py` escreve `notas-de-fonte.txt` dentro do zip e ao lado dele. Peça
sem `notas` ainda empacota, mas o script avisa, e ela **não sobe pra pasta**.

Exemplo, de `carrosseis/reserva-legal-app.json`:

> Prazo de 1 ano para aderir ao PRA, contado da notificação: Lei 12.651/2012,
> art. 59, §2º, na redação da Lei 14.595, publicada no DOU em 06/06/2023.

Número sem fonte não entra na arte, e isso já valia. A nota é a outra metade:
agora a fonte sai junto com a peça, em arquivo.

## O caminho de uma peça

Desde 16/11/2026 a peça não vai direto da produção pro cliente:

1. **Produção** monta a arte, a legenda e as notas de fonte.
2. **Revisão** confere tudo, aponta o que estiver errado e decide se aprova.
3. **Produção** aplica os ajustes e fecha o zip.
4. Só então a peça sobe pra pasta e vai pra Dra. Elisa.

A revisão acontece **uma vez por peça**. Ela aponta tudo o que tiver pra apontar
naquela passada, e o que ela aprovou não volta pra revisar de novo. Se a produção
mudar algo que a revisão não viu, isso é problema da produção, não motivo pra
uma segunda rodada.

## A marca

Em **02/11/2026** o escritório deixou de ser Gorayeb Advocacia e passou a ser
**FTG Advogados**. O símbolo F|G continua igual, a paleta continua igual. Mudou
só a palavra do lado dele, e o @ do Instagram.

| | |
| --- | --- |
| **Nome** | FTG Advogados. Nunca mais "Gorayeb Advocacia" em peça nova. |
| **Sobrenome** | "Gorayeb" continua existindo nas pessoas: Dr. Fernando Torbay Gorayeb. Isso não se troca. |
| **Logo claro** | `assets/logo-horizontal-claro.png`, palavra em creme, pra fundo escuro. |
| **Logo escuro** | `assets/logo-horizontal-escuro.png`, palavra em verde, pra fundo claro. |
| **Empilhado** | `assets/logo-empilhado.png` (claro) e `logo-empilhado-escuro.png`. |
| **Papelaria** | Timbrado e cartão em `assets/marca/`, só referência. |

**O lockup novo é mais baixo que o antigo.** Antes a palavra vinha em duas
linhas e o conjunto era 4,4 por 1; agora vem em uma linha só e o conjunto é 3
por 1. Na mesma altura de antes, "ADVOGADOS" sai pequeno demais pra ler. Por
isso o `render.mjs` tem `ESCALA_LOGO = 1.45`, que devolve ao logo a largura
óptica de antes. Mexer ali, não em cada chamada. No PDF, a altura da capa subiu
de 15 mm para 21 mm pelo mesmo motivo.

## A capa

**Desde 06/11 a capa sai do rodízio do `catalogo-telas.md`**, com a nova IDV.
Os quatro modelos abaixo são do formato anterior e valem pra peças antigas.

São **quatro modelos**, e eles se revezam. Pedido do Victor em 26/10: o feed
estava ficando com todas as capas parecidas. A regra é simples, **não repetir o
mesmo modelo em dois posts seguidos**. Dá pra ver os quatro lado a lado em
`carrosseis/demo-capas.json`.

### Capa 1 · foto (`capa-foto`)

Grid de **quatro faixas horizontais** de 337 px:

1. e 2. Foto limpa. A paisagem respira.
3. Etiqueta de assunto, título e linha de apoio, centrados na faixa.
4. Logo, dentro da sombra, em tamanho generoso.

A sombra sobe até a metade da peça, então as duas faixas de baixo têm base
escura e o texto nunca briga com o fundo. É a capa de sempre, boa quando a foto
é bonita de ponta a ponta.

### Capa 2 · meia-folha (`capa-faixa`)

Foto nos 620 px de cima, chapa verde sólida embaixo, fio dourado na emenda. A
divisão é reta, sem degradê. Campos: `kicker` (a linha dourada em caixa alta),
`titulo`, `sub`, `fonte` e `alturaFoto`, quando o texto pede mais chapa. Serve
quando a foto tem um assunto no meio que a sombra da capa 1 comeria.

**A linha de apoio vai em no máximo duas linhas.** Pedido do Victor em 26/10.
Se não couber, encurtar a frase: o detalhe que sobrar vai para a legenda.

### Capa 3 · tipográfica (`capa-tipo`)

Sem foto. O título é a arte, em 118 px, com uma palavra em dourado pelo
`*asterisco*`. Fio dourado curto em cima. Serve quando a pauta é uma pergunta ou
uma frase forte e nenhuma imagem ajuda. Vai bem com `textura: "listras"`.

### Capa 4 · clara (`capa-clara`)

Fundo creme, foto num retângulo sangrando nas laterais, título em verde. A logo
entra na versão escura sozinha. É a que **clareia o feed**, que hoje é quase todo
verde. Usar uma a cada quatro ou cinco posts, pra ela continuar fazendo efeito.

## O selo de área

Pedido da Dra. Elisa em 26/10: um marcador pequeno dizendo de que área é aquele
conteúdo. Fica **no alto, à direita**, na mesma linha do arroba, nas quatro capas
e no estático. Campo `selo`.

| Área | Texto | Cor |
| --- | --- | --- |
| Agronegócio | `Agronegócio` | dourado, texto verde |
| Previdenciário | `Área Previdenciária` | areia, texto verde |
| Empresarial | `Área Empresarial` | bordô, texto creme |
| Trabalhista rural | `Área Trabalhista` | marrom, texto creme |
| Institucional | `Institucional` | verde, texto areia |

A cor sai sozinha do texto do selo. Pra forçar outra, `seloCor`. **O selo só entra
na capa**, nunca no miolo, e quando ele aparece a etiqueta de assunto da capa 1 é
opcional: as duas juntas pesam.

## Sigla

**Sigla nova aparece explicada na mesma tela**, sempre. O Victor leu "O PRA,
passo a passo" como "o para, passo a passo", e tinha razão: em português a
sigla some dentro da preposição, e ninguém tem obrigação de saber o que é
Programa de Regularização Ambiental.

CAR e INSS já estão na boca do público e passam. APP passa porque a peça
inteira explica. PRA, PGRTR, PPP, CNIS e CadÚnico não passam: ou vêm por
extenso, ou vêm com a tradução do lado, na mesma tela.

## Quando o texto encolhe

Tela não é lugar de apertar texto. Mas quando ele não cabe, **corta item, nunca
condição**. Em 03/11 a tela do PRA perdeu o "anterior a 22/07/2008" pra caber, e
com ele perdeu o sentido: sem a data, parecia que qualquer multa velha vira
serviço ambiental. O Victor pegou.

A ordem pra encurtar é esta:

1. Tirar palavra que não carrega informação ("o próprio", "na prática").
2. Tirar um item inteiro da lista.
3. Mudar o tipo da tela, que é o que costuma resolver de verdade.

Data, prazo, percentual e condição são a informação. Se eles não couberem, a
tela está errada, não o texto.

**Medidas que já doeram:** em `lista` com `meiaFoto`, item acima de 35
caracteres quebra em duas linhas, e o remate acima de 45 cai pra fora da tela.
Em `itens`, menos de três itens deixa meia tela vazia.

## O que entra no miolo

Alternar. Nenhum fundo repete dentro do mesmo carrossel.

- **Fundos**: verde, off-white, branco, areia, bordô, marrom, foto com véu.
- **Texturas**: listras, marca d'água (opcional), ou nada.
- **Figuras**: donut, blocos, barras, tabela, mapa, números, cerca e linha do tempo.
  Proporção perto dos extremos vai de **blocos**; no meio do caminho, de **rosca**.
  Com 96% o anel fecha e vira um círculo, que não informa nada. Pelo menos uma por
  carrossel, que é o que diferencia o nosso do que já estava sendo publicado.
  Quando a pauta tem uma coisa concreta (uma cerca, uma porteira, uma divisa),
  desenhar a coisa vale mais que um gráfico genérico.
- **Ícones de linha** (`boi`, `navio`, `dinheiro`, `mapa`, `documento`) em cima
  de cada cifra, pra dar o assunto num relance. Nunca sozinhos, sempre com o
  número.
- **Mapa com mais de um destaque** vira bolha proporcional numerada, com a
  legenda embaixo repetindo o número. Texto solto dentro do desenho estoura a
  margem da peça.

## Quando vem uma referência

O Victor manda um post de outro perfil. **A regra é quase cópia da estrutura,
com a nossa identidade.**

1. **Ver as artes, não só a legenda.** Slide a slide: quantos são, o que cada um
   carrega, onde entra gráfico, onde entra ícone, como fecha. A legenda sozinha
   não mostra isso e leva a um carrossel mais pobre que o original.
2. **Seguir o conteúdo, não o desenho.** Mesma quantidade de slides, mesmo
   assunto, mesmo nível de detalhe. Se eles foram mais visuais e didáticos, a
   nossa também vai. Mas **a espinha visual tem que ser outra**: se eles empilham
   cinco telas de número gigante, a gente distribui a mesma informação em chapa
   de texto, linha do tempo, tabela, blocos e números em diagonal. Juntar três
   cifras deles num slide só já muda o ritmo inteiro.
   Nenhum desenho se repete em dois slides seguidos.
3. **Trocar só a casca.** Nossa paleta, nossa tipografia, nossos ícones, nosso
   jeito de desenhar gráfico. O conteúdo e o encadeamento ficam.
   **Reescrever todo o texto**, inclusive título de slide e nome de item de
   lista. Mesma informação, outras palavras: estrutura a gente copia, frase não.
   Quando a referência fala com um público diferente do nosso (eles falam com
   advogado, a Gorayeb fala com produtor), muda o destinatário, não a lista.
4. **Conferir cada informação** em fonte independente antes de entrar na arte.
   Corrigir o que estiver errado e **avisar na entrega** o que foi corrigido e
   por quê.
5. **Melhorar o fechamento** se o deles for melhor que o nosso padrão. Vale
   copiar a ideia do fecho.

Para baixar a referência: `python3 docs/gorayeb/ig.py "<link>" <pasta>`. A rede
precisa permitir `www.instagram.com` e `*.cdninstagram.com`, com o curinga, que
os arquivos ficam em subdomínio regional.

## O eixo: informar, não medir

A pauta de mudança de lei existe para **o público entender o que mudou**, não
para medir o tamanho do impacto no setor. Projeção de custo e de emprego é
assunto de entidade, e empilhada vira lobby.

Na arte entra: **o que muda, quando começa, quem entra, quem fica de fora e o
que fazer.** Um número de contexto basta, o que responde "isso me pega?". As
projeções vão para a legenda, com a ressalva de metodologia junto.

O teste é simples: alguém que não entende nada de PEC consegue explicar a
mudança depois de passar o dedo? Se a resposta depende de ler, falta desenho.
Foi assim que nasceu a figura `semana`: catorze quadrados explicam a escala 6x1
sem uma linha de texto.

## Linguagem

Dois registros, conforme a pauta.

**Curto**, para pauta de opinião, data comemorativa e conceito: frase seca,
espelhada, pouca palavra por slide. É o padrão.

**Longo**, para mudança de lei, prazo e número: parágrafo corrido, registro
técnico, até 10 slides. Nesse caso **menos frase de efeito**: o título do slide
descreve o que vem, não faz piada nem trocadilho. A referência é como os
escritórios grandes do agro escrevem no LinkedIn.

Nos dois: a casa afirma seco, nega e corrige, espelha duas frases e fala com o produtor.
**Nunca fala sobre o próprio post.** Fora: "entenda", "veja", "confira", "em uma
imagem", "neste carrossel", "tudo o que você precisa saber". A regra inteira,
com os exemplos levantados das peças publicadas, está no guia de conteúdo.

## De quem é o assunto

O padrão é **cenário nacional**: a pauta é o setor, não o escritório. Nada de
foto da casa, da equipe ou da família na arte, a não ser que o Victor peça. O
escritório aparece no fim, na logo e na chamada.

## Foto

1. **Banco da Gorayeb primeiro** quando a pauta é da casa. Escritório, equipe, Fernando, as aplicações da
   marca. Publicam sem ressalva.
2. **Pinterest só pro cenário de campo**, e com termo que diga Brasil:
   *"fazenda brasileira cerrado mineiro"*, não *"fazenda cerca"*.
3. Abrir em tamanho cheio e descartar **marca d'água** de banco ou assinatura de
   fotógrafo, e qualquer coisa com **cara de IA**: madeira uniforme demais, gado
   simétrico, telhado regular demais, luz sem direção. Retrato de stock sorrindo
   pra câmera quase sempre é IA.
4. Quando a foto tem rosto, conferir o corte com `foco` no JSON. O padrão corta
   no centro e decapita gente em pé.

## Número e data

**Sem fonte não entra na arte.** O contrato exige que toda informação factual
seja verificável. Dado de órgão oficial ou de entidade do setor, com a fonte
escrita no slide.

Data histórica que **diverge entre fontes não entra**. Fica de fora e, se for
importante, vai avisado na entrega. Retrato de figura histórica também não: ou
tem autorização do acervo, ou não vai.

## O estático

Uma tela só, 1080 × 1350. A frase é a peça; o desenvolvimento inteiro vai na
legenda. Segue o que o feed já faz: uma frase de contexto em corpo normal e a
virada em **caixa alta dourada**, marcada com `*asterisco*` no JSON.

Leva etiqueta, logo e, quando houver base legal, a fonte no rodapé. Serve bem
para regra com exceção, que é onde uma frase curta rende mais que dez slides.

## A vaga

Anúncio de contratação sai em duas peças, **feed 1080×1350 e stories 1080×1920**,
do mesmo JSON: o slide de stories só leva `formato: "stories"`.

**O feed leva o mínimo que faz alguém se candidatar:** cargo, cidade, presencial
ou não, dois ou três requisitos de uma linha, e o e-mail com o assunto do envio.
**Respiro vem de cortar item, não de apertar entrelinha.** Quando a peça passa de
uns cinco itens entre todos os blocos, o jeito de arejar é tirar linha, não
diminuir corpo: o que sai do feed continua no stories e na legenda.

**O stories leva muito mais**, porque tem 570px a mais de altura: as atribuições e
os requisitos em `blocos`, cada um com subtítulo dourado, e o `remate` com
remuneração e o que a cidade oferece. É a peça que alguém abre com tempo.

Aqui a **foto é do escritório**, não cenário nacional. É a exceção: quem vai se
candidatar quer ver onde trabalharia.

O stories ganha margem extra em cima e embaixo, que é onde o Instagram põe a
própria interface. Nada de texto encosta ali.

**A legenda de vaga é do cliente.** Vaga não segue a linguagem da casa: quem
define o texto é o escritório, que é quem vai receber o currículo. A agência
formata e aponta o que destoa, não reescreve por conta.

**Prazo só entra se estiver certo.** Data de inscrição vencida ou que não bate com
a data do envio fica de fora até o cliente confirmar. Confirmada, ela vira a
`chamada`: uma linha de ação logo acima da caixa do e-mail, com a data em dourado.

## O roteiro de vídeo

Roteiro sai em dois pedaços: **a narração**, pronta pra colar no sintetizador, e **a
decupagem**, que diz o que aparece na tela em cada bloco.

A narração usa o padrão de marcação do Victor: as emoções em colchete antes da frase
(`[warm][thoughtful]`, `[firm][serious]`), e `[pause]` marcando a respiração, tanto
entre blocos quanto dentro da frase. **Número sempre por extenso**, "sessenta" e não
"60": a voz lê certo e nunca solta "cinco cinco" no lugar de "cinquenta e cinco".

Cada roteiro aponta **o bloco que não pode errar**, que é a frase onde o vídeo ganha
ou perde. Serve pra saber onde refazer o take se a voz não entregar.

Imagem: **foto real do banco com push-in de 3%**, nunca imagem gerada. O público do
agro reconhece gente de IA na hora e aí perde a confiança no resto. Número e frase
vão em tipografia sobre fundo chapado da paleta, igual ao carrossel.

## Um bloco fala de uma coisa só

Pilar ocupa a semana inteira, terça inclusive. Nada de intercalar assunto porque uma
peça de outro bloco já estava pronta: isso resolve problema de produção, não de
audiência. Quem abre o feed não sabe nem liga que o vídeo já estava editado.

**Transição é um bloco terminando antes do outro começar, não dois se alternando.**
Uma peça do bloco anterior encostando na abertura do novo, tudo bem. Duas se
revezando com as do novo por uma semana, não: o feed fica sem assunto.

Peça pronta que não cabe na transição não se joga fora, vai pra segunda onda do
pilar dela. Peça não produzida volta pra fila.

## Plano de conteúdo pro cliente

Quando um bloco vai pra aprovação, ele sai em PDF com **uma peça por página**: data,
formato, objetivo, roteiro e fontes. Nada de bastidor de produção. O Victor aprovou
esse formato no plano previdenciário de 22/10; o gerador está em
`calendario/plano-previdenciario/gerar.py`, com versão de tela pra comentar.

## Como entrego

**Toda vez que fecho conteúdo, vão três coisas**, sem precisar pedir:

1. **O zip** de cada peça, com as artes numeradas na ordem do post e o
   `legenda.txt` dentro.
2. **O .txt da legenda** solto, pra colar direto sem abrir o zip.
3. **O calendário editorial atualizado**, em Excel, com o status da peça já
   marcado e a data no nome do arquivo.

A sequência:

```
node docs/gorayeb/render.mjs docs/gorayeb/carrosseis/<peça>.json
python3 docs/gorayeb/empacota.py docs/gorayeb/carrosseis/<peça>.json
# marcar o status em calendario/plano.json e mudar atualizado_em
python3 docs/gorayeb/calendario/gerar.py
```

## Diário

Toda entrega ou decisão nova entra no `diario.md`, que é o resumo do que já foi
feito. É pra consultar lá em vez de rolar conversa.

## Limites da OAB

Informativo e educativo. Sem promessa de resultado, sem "melhor" ou "maior",
sem honorário, sem caso de cliente. Quem aprova é o Fernando.

## Balanceamento de texto (regra do Victor, 10/11)

Quebra de linha se decide por frase, não pela largura da caixa. Antes de
entregar, olhar cada bloco de texto e quebrar à mão:

1. **Uma frase por linha** quando o bloco tem duas frases curtas. A segunda
   frase nunca começa no fim da linha de cima ("...do acerto. Cada" / "verba
   tem..."): ela desce inteira.
2. **Título com peso misturado:** a parte em regular numa linha, a parte em
   bold (ou dourada) na de baixo. "O que fechar / com o safrista."
3. **Nenhuma palavra sozinha** fechando bloco, e nenhuma linha com menos de um
   terço da largura da de cima.
4. **Se a frase não cabe numa linha**, alargar a caixa ou diminuir um ponto o
   corpo antes de deixar ela quebrar. Se ainda assim quebrar, as linhas ficam
   com largura parecida.
5. Conferir no PNG em tamanho cheio, bloco por bloco, antes do zip.

Exemplos que o Victor corrigiu: "Da porteira ao tribunal" (15/11) e "Cada verba
tem sua regra e sua data" (27/11), as duas descendo pra linha de baixo inteiras.

## Antes de mandar pra revisão: o roteiro contra a fonte (05/12)

O erro que a Dra. Elisa mais pega é a condição ou a palavra exata que some quando o roteiro simplifica a lei. A produção confere o roteiro aprovado contra a fonte, e não só a arte contra o roteiro:

- **Teto e prazo:** todo caminho tem limite (o atestado pelo Meu INSS vale até 90 dias; o prazo do mandado de segurança é de 120 dias).
- **A palavra jurídica exata:** "herança" não é "patrimônio"; "terra nua" não é "terra"; "risco grave e iminente" não é "risco grave".
- **A exceção inteira:** quando a lei lista três casos, a peça traz os três ou não cita nenhum.
- **Foto:** sem rótulo de marca legível e sem gente identificável sem autorização.
- **Selo:** na cor da tabela acima.

## Toda arte sobe com a legenda do lado (09/12)

O estático do EPI foi postado em 07/12 sem legenda. O zip tinha a legenda, mas na pasta do Drive a imagem ficou sozinha: ela foi renomeada de 04-12 pra 07-12 e o .txt de mesmo nome nunca foi criado. O portal só acha a legenda pelo arquivo de mesmo nome (`07-12 ftg-epi.jpg` + `07-12 ftg-epi.txt`).

- Toda imagem que sobe pro Drive leva um .txt com **o mesmo nome**, na mesma pasta.
- Mudou a data ou o nome da imagem: muda o do .txt junto.
- Antes de dar a semana como pronta, confere a pasta: cada .jpg com o seu .txt.

## Estático: imagem e legenda com o mesmo nome (09/12)

Pedido do Victor: todo estático sai com a imagem e a legenda nomeadas, e com **exatamente o mesmo nome**, não só a pasta. Ex.: `ftg-09-12-auxilio-incapacidade.jpg` + `ftg-09-12-auxilio-incapacidade.txt`. Nada de `01.jpg` e `legenda.txt` em estático. As notas de fonte ficam no `notas-de-fonte.txt`, que é pra Dra. Elisa e não sobe pra pasta do portal.

## Entrega direto no Drive da FTG (15/12)

Pedido do Victor: em vez de mandar zip, a peça aprovada vai direto pro Drive da FTG, na pasta CRIATIVOS (`1Y82l_m9TR6O10NXjt8ftqpoFMeVIoOGd`).

- **Conteúdo do mês:** depois de aprovado, entra em `CRIATIVOS/<ano>/<MÊS>` (ex.: `2026/DEZEMBRO`), com a legenda de mesmo nome do lado.
- **O que não é do mês** (aniversários, placas, peças avulsas): uma pasta própria dentro de CRIATIVOS, com nome em caixa alta (ex.: `ARTES ANIVERSÁRIO`, id `1hZVdbZfAhY0VFL_4hd3IS2oyLYaTStgF`).
- **Artes de aniversário não levam legenda:** a equipe escreve na hora de postar.
