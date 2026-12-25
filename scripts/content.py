HERO = '    <section class="hero">\n      <div>\n        <p class="eyebrow">STUDIO NOW / PROJETO CONCEITUAL</p>\n        <h1>Cor.<br>Forma.<br><em>Movimento.</em></h1>\n        <p class="intro">Um laboratório visual de design gráfico. Explore como formas, contrastes e ritmos transformam uma composição.</p>\n        <a class="button" href="/estudos/">Explorar estudos</a>\n      </div>\n      <div class="hero-art" aria-hidden="true">\n        <div class="art-grid"></div><div class="art-orb"></div><div class="art-block"></div><div class="art-ring"></div>\n        <span>N<span>O</span>W.</span><small>ESTUDO VISUAL Nº 01</small>\n      </div>\n    </section>\n'
CARDS = '      <div class="gallery">\n        <article class="card">\n          <div class="poster visual" aria-hidden="true"><div class="poster-circle"></div><span>FORMA<br><i>EM FOCO.</i></span><small>ESTUDO / 01</small></div>\n          <div class="card-copy"><p class="label">PUBLICIDADE · COMPOSIÇÃO</p><h3><a href="/estudos/forma-em-foco/">Forma em foco <span aria-hidden="true">↗</span></a></h3><p>Estudo de hierarquia visual, tipografia e contraste em um cartaz abstrato.</p></div>\n        </article>\n        <article class="card">\n          <div class="identity visual" aria-hidden="true"><div class="identity-card"><span>n<span class="dot">.</span></span><small>ESTÚDIO CONCEITUAL</small></div><div class="identity-card second"><div class="identity-mark"></div><small>01 / IDENTIDADE</small></div></div>\n          <div class="card-copy"><p class="label">IDENTIDADE VISUAL · CARTÕES</p><h3><a href="/estudos/uma-marca-varias-formas/">Uma marca, várias formas <span aria-hidden="true">↗</span></a></h3><p>Exercício de consistência gráfica aplicado a cartões conceituais, sem dados pessoais.</p></div>\n        </article>\n        <article class="card">\n          <div class="color visual" aria-hidden="true"><div></div><div></div><div></div><span>RITMO<br>DE COR.</span></div>\n          <div class="card-copy"><p class="label">DIREÇÃO DE ARTE · COR</p><h3><a href="/estudos/ritmo-de-cor/">Ritmo de cor <span aria-hidden="true">↗</span></a></h3><p>Composição geométrica em que blocos e intervalos definem o ritmo visual.</p></div>\n        </article>\n      </div>\n'
MOTION = '    <section class="motion-section" id="motion">\n      <div class="motion-copy">\n        <p class="eyebrow">02 / INTERAÇÃO</p>\n        <h2>O movimento muda a percepção.</h2>\n        <p>Experimente paletas e uma animação geométrica. O movimento só é iniciado por você e pode ser interrompido a qualquer momento.</p>\n        <div id="controls" hidden>\n          <fieldset><legend>Paleta de cores</legend>\n            <div class="swatches">\n              <button type="button" data-palette="solar" class="swatch solar" aria-pressed="true">Solar</button>\n              <button type="button" data-palette="violet" class="swatch violet" aria-pressed="false">Violeta</button>\n              <button type="button" data-palette="ocean" class="swatch ocean" aria-pressed="false">Oceano</button>\n            </div>\n          </fieldset>\n          <fieldset><legend>Composição</legend><div class="swatches option-group">\n              <button type="button" data-layout="balanced" aria-pressed="true">Equilíbrio</button>\n              <button type="button" data-layout="diagonal" aria-pressed="false">Diagonal</button>\n              <button type="button" data-layout="centered" aria-pressed="false">Central</button>\n          </div></fieldset>\n          <fieldset><legend>Velocidade do movimento</legend><div class="swatches option-group">\n              <button type="button" data-speed="slow" aria-pressed="false">Lenta</button>\n              <button type="button" data-speed="normal" aria-pressed="true">Média</button>\n              <button type="button" data-speed="fast" aria-pressed="false">Rápida</button>\n          </div></fieldset>\n          <button id="toggle" class="button" type="button" aria-pressed="false">Iniciar movimento</button>\n          <button id="reset" class="secondary" type="button">Restaurar padrão</button>\n          <p id="status" role="status" aria-live="polite">Paleta Solar. Movimento pausado.</p>\n        </div>\n        <noscript><p>Ative o JavaScript para experimentar as paletas e animações.</p></noscript>\n      </div>\n      <div id="canvas" class="canvas" data-palette="solar" data-layout="balanced" data-speed="normal" aria-hidden="true">\n        <div class="motion-ring"></div><div class="motion-orb"></div><div class="motion-square"></div><span>NOW.</span>\n      </div>\n    </section>\n'
ABOUT = '    <section class="section about" id="sobre">\n      <p class="eyebrow">03 / SOBRE O PROJETO</p>\n      <h2>Design que explora possibilidades.</h2>\n      <p>Inspirado no Studio Now original, este projeto pessoal de Michaela Galbiati explora a psicologia das cores como tema de design, formas geométricas e princípios de motion design. Esta versão utiliza exclusivamente elementos gráficos criados em CSS, sem marcas de terceiros, imagens, fontes externas, vídeos ou áudio.</p>\n      <p>É uma demonstração educacional do trabalho de front-end, sem prestação de serviços, cadastro ou contato comercial.</p>\n    </section>\n'
STUDIES = [
    {
      "slug": "forma-em-foco", "title": "Forma em foco", "tag": "01 / COMPOSIÇÃO & HIERARQUIA",
      "lead": "Um cartaz abstrato em que uma única forma dominante conduz a leitura. O círculo deslocado equilibra uma mensagem curta e direta.",
      "visual": '<div class="poster visual"><div class="poster-circle"></div><span>FORMA<br><i>EM FOCO.</i></span><small>ESTUDO / 01</small></div>',
      "palette": [("#F59A69", "Pêssego"), ("#4D337D", "Roxo profundo"), ("#FFF7DD", "Marfim"), ("#231A2C", "Carvão")],
      "choices": ["O círculo ocupa uma área ampla para criar uma âncora antes da leitura do título.", "O bloco de texto adota duas tonalidades para separar a entrada e a ênfase.", "As margens abertas isolam o número do estudo e evitam a competição entre elementos."],
      "process": ["Definir um elemento principal e organizar os textos em torno dele.", "Usar a grade como referência de distância, sem exigir simetria.", "Testar a leitura em tamanho reduzido e preservar contraste e espaço negativo."],
      "variation": '<div class="poster visual variation poster-alt"><div class="poster-circle"></div><span>FORMA<br><i>EM FOCO.</i></span><small>VARIAÇÃO / 01</small></div>',
      "note": "Ao deslocar o círculo para baixo e mover o título para cima, a peça ganha uma leitura mais editorial. O contraste permanece, mas a direção do olhar muda."
    },
    {
      "slug": "uma-marca-varias-formas", "title": "Uma marca, várias formas", "tag": "02 / IDENTIDADE & SISTEMA",
      "lead": "Duas aplicações conceituais exploram uma identidade modular: marca tipográfica simples, sinal geométrico e cores que se alternam.",
      "visual": '<div class="identity visual"><div class="identity-card"><span>n<span class="dot">.</span></span><small>ESTÚDIO CONCEITUAL</small></div><div class="identity-card second"><div class="identity-mark"></div><small>01 / IDENTIDADE</small></div></div>',
      "palette": [("#E7FF98", "Lima"), ("#23212B", "Noite"), ("#8D5BE7", "Acento"), ("#D7DFC9", "Névoa")],
      "choices": ["O sinal tipográfico curto privilegia reconhecimento em diferentes escalas.", "O par claro/escuro dá flexibilidade às aplicações sem mudar os elementos fundamentais.", "O símbolo pode funcionar isolado ou ao lado da assinatura."],
      "process": ["Escolher um conjunto limitado de elementos recorrentes.", "Aplicar o sistema em duas faces de um cartão conceitual.", "Verificar a hierarquia e o contraste em formatos menores e maiores."],
      "variation": '<div class="identity visual variation identity-alt"><div class="identity-card"><span>n<span class="dot">.</span></span><small>ESTÚDIO CONCEITUAL</small></div><div class="identity-card second"><div class="identity-mark"></div><small>02 / IDENTIDADE</small></div></div>',
      "note": "A versão alinhada troca o gesto diagonal por estabilidade. As duas composições usam a mesma assinatura e demonstram consistência sem repetir a mesma estrutura."
    },
    {
      "slug": "ritmo-de-cor", "title": "Ritmo de cor", "tag": "03 / DIREÇÃO DE ARTE & COR",
      "lead": "Três massas geométricas organizam uma sequência de alturas, curvas e intervalos. A cor aqui funciona como estrutura, não apenas como acabamento.",
      "visual": '<div class="color visual"><div></div><div></div><div></div><span>RITMO<br>DE COR.</span></div>',
      "palette": [("#E7FF98", "Lima"), ("#FB8B6D", "Coral"), ("#8B6DE0", "Violeta"), ("#C3A1F8", "Lilás")],
      "choices": ["Os módulos compartilham largura, mas variam em altura para criar ritmo.", "Curvas alternadas introduzem continuidade sem depender de linhas diagonais.", "O título ocupa uma área reservada, em contraste com o fundo lilás."],
      "process": ["Definir a grade em três colunas iguais.", "Alternar a repetição de formas com pequenas mudanças de comprimento.", "Experimentar a sequência cromática e manter espaço suficiente para o título."],
      "variation": '<div class="color visual variation color-alt"><div></div><div></div><div></div><span>RITMO<br>DE COR.</span></div>',
      "note": "A nova sequência aproxima alturas e inverte parte das curvas. Assim é possível comparar uma cadência mais suave com a composição original, de contrastes marcados."
    }
]

def swatches(study):
    return '<ul class="palette-list">' + ''.join(f'<li><span style="--chip:{color}"></span><div><strong>{name}</strong><code>{color}</code></div></li>' for color,name in study["palette"]) + '</ul>'

def detail(study, next_study):
    choices = ''.join(f'<li>{x}</li>' for x in study["choices"])
    process = ''.join(f'<li>{x}</li>' for x in study["process"])
    return f'''
    <section class="section page-head">
      <p class="crumb"><a href="/estudos/">Estudos</a> / {study["title"]}</p>
      <p class="eyebrow">{study["tag"]}</p>
      <h1>{study["title"]}</h1><p class="intro">{study["lead"]}</p>
    </section>
    <section class="section study-grid">
      <figure>{study["visual"]}<figcaption>Composição original de demonstração, construída em CSS.</figcaption></figure>
      <div><p class="eyebrow">01 / DIREÇÃO VISUAL</p><h2>Decisões de projeto</h2><ul class="detail-list">{choices}</ul>
      <h3>Paleta da peça</h3>{swatches(study)}</div>
    </section>
    <section class="section study-grid reverse-study">
      <div><p class="eyebrow">02 / EXPERIMENTAÇÃO</p><h2>Uma segunda leitura</h2><p class="intro">{study["note"]}</p>
      <h3>Processo de construção</h3><ol class="detail-list">{process}</ol></div>
      <figure>{study["variation"]}<figcaption>Variação do mesmo sistema visual; não representa campanha ou cliente.</figcaption></figure>
    </section>
    <section class="section next-strip"><a class="secondary" href="/estudos/">Todos os estudos</a><a class="button" href="/estudos/{next_study["slug"]}/">Próximo: {next_study["title"]} →</a></section>
    '''

def catalog():
    return '''
    <section class="section page-head"><p class="eyebrow">01 / PORTFÓLIO CONCEITUAL</p><h1>Estudos de design.</h1>
    <p class="intro">Três experimentos visuais em HTML e CSS. Explore a forma, a identidade e o ritmo e descubra o raciocínio por trás de cada composição.</p></section>
    <section class="section catalog"><h2>Escolha um estudo</h2>''' + CARDS + '''
    <div class="note"><strong>Sobre as peças:</strong> exercícios pessoais, sem clientes, trabalhos contratados ou campanhas reais.</div>
    </section>
    <section class="section next-strip"><div><p class="eyebrow">EXPERIMENTE</p><h2>Da observação à criação.</h2><p class="intro">Leve os conceitos para uma composição interativa.</p></div><a class="button" href="/laboratorio/">Abrir laboratório →</a></section>
    '''

HOME = HERO + '''
<section class="section"><div class="section-head"><div><p class="eyebrow">01 / PORTFÓLIO CONCEITUAL</p><h2>Três maneiras de olhar.</h2></div><p>Explore os estudos completos, suas escolhas de composição, paletas e variações.</p></div>''' + CARDS + '''
<a class="secondary" href="/estudos/">Ver catálogo de estudos →</a></section>
<section class="section next-strip"><div><p class="eyebrow">02 / INTERAÇÃO</p><h2>Crie sua própria composição.</h2><p class="intro">Teste um arranjo de formas, escolha uma paleta e compare resultados. O movimento é sempre opcional.</p></div><a class="button" href="/laboratorio/">Abrir laboratório →</a></section>
<section class="section about"><p class="eyebrow">03 / O STUDIO</p><h2>Design como investigação.</h2><p>Projeto pessoal de Michaela Galbiati, dedicado à experimentação visual e ao desenvolvimento web.</p><a class="secondary" href="/sobre/">Conhecer o projeto →</a></section>
'''

LAB = '''
<section class="section page-head"><p class="eyebrow">02 / LABORATÓRIO VISUAL</p><h1>Experimente a percepção.</h1><p class="intro">Mude as cores, a posição das formas e a velocidade. Compare dois estados estáticos da composição, sem enviar dados e sem cadastro.</p></section>
''' + MOTION + '''
<section class="section" id="comparison" hidden><p class="eyebrow">03 / COMPARAÇÃO</p><h2>Compare duas amostras.</h2><p class="intro">Escolha as características acima e salve uma amostra em cada cartão. As amostras registram paleta, composição e velocidade; o quadro comparativo permanece estático.</p>
<div class="sample-grid">
  <article class="sample"><h3>Amostra A</h3><div id="sample-a-preview" class="canvas" data-palette="solar" data-layout="balanced" aria-hidden="true" hidden><div class="motion-ring"></div><div class="motion-orb"></div><div class="motion-square"></div><span>NOW.</span></div><p id="sample-a-description">Nenhuma amostra salva.</p><button class="secondary" data-save="a" type="button">Salvar amostra A</button><button class="secondary" data-restore="a" type="button" disabled>Aplicar A</button></article>
  <article class="sample"><h3>Amostra B</h3><div id="sample-b-preview" class="canvas" data-palette="solar" data-layout="balanced" aria-hidden="true" hidden><div class="motion-ring"></div><div class="motion-orb"></div><div class="motion-square"></div><span>NOW.</span></div><p id="sample-b-description">Nenhuma amostra salva.</p><button class="secondary" data-save="b" type="button">Salvar amostra B</button><button class="secondary" data-restore="b" type="button" disabled>Aplicar B</button></article>
</div><p id="sample-status" role="status" aria-live="polite"></p><button id="clear" class="secondary" type="button">Limpar amostras</button></section>
'''

ABOUT_PAGE = '''
<section class="section page-head"><p class="eyebrow">03 / SOBRE O PROJETO</p><h1>O Studio Now.</h1><p class="intro">Um território experimental para design, cor, forma e movimento.</p></section>
''' + ABOUT + '''
<section class="section"><div class="section-head"><div><p class="eyebrow">O MÉTODO</p><h2>Do conceito à interface.</h2></div><p>As decisões de design são explicadas nas páginas dos estudos e as variáveis podem ser exploradas no laboratório.</p></div>
<div class="gallery"><article class="card card-copy"><p class="label">01 / PESQUISA</p><h3>Observar</h3><p>Escolher relações entre proporção, contraste e repetição antes de combinar efeitos.</p></article><article class="card card-copy"><p class="label">02 / EXPLORAÇÃO</p><h3>Comparar</h3><p>Construir variações e reconhecer o que muda quando apenas uma característica é alterada.</p></article><article class="card card-copy"><p class="label">03 / ENTREGA</p><h3>Documentar</h3><p>Explicar as escolhas e criar páginas responsivas, acessíveis por teclado e sem movimento automático.</p></article></div></section>
<section class="section next-strip"><div><p class="eyebrow">TECNOLOGIA</p><h2>Uma experiência independente.</h2><p class="intro">HTML estático, CSS e JavaScript nativo. Nenhum recurso externo, cadastro ou rastreamento.</p></div><a class="button" href="/estudos/">Explorar os estudos →</a></section>
'''


# Expanded edition: the original hero, first three visuals, styles and lab are preserved.
from expansion import NEW_STUDIES, PILLARS
from html import escape as esc

STUDIES += NEW_STUDIES
for study,category,application in zip(STUDIES[:3],["PUBLICIDADE","IDENTIDADE VISUAL","DIREÇÃO DE ARTE"],[
 "Cartaz de divulgação conceitual: hierarquia de texto e forma para leitura em diferentes tamanhos.",
 "Sistema gráfico conceitual: marca tipográfica, cartões e linguagem visual consistente.",
 "Direção de arte conceitual: ritmo, repetição e variações cromáticas para peças editoriais e digitais."
]):
 study["category"]=category
 study["application"]=application

def new_card(study):
 return f'''<article class="card project-card" data-project data-category="{esc(study['category'])}" data-search="{esc(study['title']+' '+study['tag']+' '+study['lead']+' '+study['application'])}">
 <a href="/estudos/{study['slug']}/" class="visual-link" aria-hidden="true" tabindex="-1">{study["visual"]}</a>
 <div class="card-copy"><p class="label">{esc(study['tag'])}</p><h3><a href="/estudos/{study['slug']}/">{esc(study['title'])} <span aria-hidden="true">↗</span></a></h3><p>{esc(study['lead'])}</p></div></article>'''

def original_cards():
 # preserve exact original artwork markup; add filter metadata to outer cards only.
 cards=CARDS
 for study in STUDIES[:3]:
  cards=cards.replace('<article class="card">',f'<article class="card project-card" data-project data-category="{esc(study["category"])}" data-search="{esc(study["title"]+" "+study["tag"]+" "+study["lead"])}">',1)
 return cards

EXTRA_CARDS='<div class="gallery extra-gallery">'+''.join(new_card(s) for s in NEW_STUDIES)+'</div>'
ALL_CARDS=original_cards().rsplit('</div>',1)[0]+''.join(new_card(s) for s in NEW_STUDIES)+'</div>'
def pillar_cards():
 symbols=['<span class="pillar-swatches"><i></i><i></i><i></i></span>','<span class="pillar-shapes"><i></i><i></i><i></i></span>','<span class="pillar-frames"><i></i><i></i><i></i></span>']
 return '<div class="pillar-grid">'+''.join(f'''<a class="pillar" href="/conceitos/{key}/">{symbols[i]}<span class="eyebrow">0{i+1} / CONCEITO</span><h3>{title} <span>↗</span></h3><p>{heading}</p></a>''' for i,(key,title,heading,_,_,_) in enumerate(PILLARS))+'</div>'

def concepts():
 return '''<section class="section page-head"><p class="eyebrow">DIREÇÃO DE ARTE / PRINCÍPIOS</p><h1>Cor. Forma. Movimento.</h1><p class="intro">Três dimensões que se encontram na criação visual. Descubra como o contraste, a composição e o tempo ajudam a transmitir uma ideia.</p></section>'''+f'<section class="section">{pillar_cards()}</section>'+'''<section class="section next-strip"><div><p class="eyebrow">NA PRÁTICA</p><h2>Experimente antes de decidir.</h2><p class="intro">O laboratório permite combinar as três dimensões; compare duas amostras e observe o que muda.</p></div><a class="button" href="/laboratorio/">Abrir laboratório →</a></section>'''

def color_demo():
 return '''<section class="section concept-demo"><div class="demo-copy"><p class="eyebrow">EXPERIMENTO / CONTRASTE</p><h2>O mesmo texto, outra leitura.</h2><p>Alterne fundo e cor do texto para observar como os pares cromáticos afetam a legibilidade.</p><div id="contrast-controls" class="demo-controls" hidden><label>Fundo<select id="contrast-bg"><option value="#E7FF98">Lima</option><option value="#FB8B6D">Coral</option><option value="#C3A1F8">Lilás</option><option value="#23212B">Noite</option></select></label><label>Texto<select id="contrast-fg"><option value="#23212B">Noite</option><option value="#FFF7DD">Marfim</option><option value="#4D337D">Roxo profundo</option></select></label><p id="contrast-status" role="status">Contraste: —</p><small>A razão mede luminosidade relativa. Não é uma avaliação completa de acessibilidade.</small></div></div><div class="contrast-preview" id="contrast-preview" style="background:#E7FF98;color:#23212B"><strong>LEIA<br>COM<br>CLAREZA<span>.</span></strong><small>ESTUDO / COR</small></div></section>'''

def form_demo():
 return '''<section class="section concept-demo"><div class="demo-copy"><p class="eyebrow">EXPERIMENTO / EQUILÍBRIO</p><h2>Uma forma, três arranjos.</h2><p>Troque a disposição de círculo, quadrado e anel. As cores permanecem iguais; a posição modifica a relação entre os elementos.</p><div class="option-group swatches" id="form-controls" hidden><button type="button" data-composition="balanced" aria-pressed="true">Equilíbrio</button><button type="button" data-composition="diagonal" aria-pressed="false">Diagonal</button><button type="button" data-composition="centered" aria-pressed="false">Central</button></div><p id="form-status" role="status">Composição em equilíbrio.</p></div><div class="canvas form-preview" id="form-preview" data-palette="solar" data-layout="balanced" aria-hidden="true"><div class="motion-ring"></div><div class="motion-orb"></div><div class="motion-square"></div><span>NOW.</span></div></section>'''

def movement_demo():
 return '''<section class="section concept-demo"><div class="demo-copy"><p class="eyebrow">EXPERIMENTO / TEMPO</p><h2>Da pausa ao movimento.</h2><p>Este gesto usa as mesmas formas e cores do Studio Now. Você escolhe quando iniciar e parar, com respeito à preferência de movimento reduzido.</p><button class="button" id="concept-motion-toggle" type="button" aria-pressed="false" hidden>Iniciar sequência</button><p id="movement-status" role="status">Sequência pausada.</p><a class="secondary" href="/laboratorio/">Controle de velocidade e paleta ↗</a></div><div class="visual motion-experiment" id="motion-experiment" aria-hidden="true"><i></i><i></i><i></i><b>R<br>I<br>T<br>M<br>O.</b></div></section>'''

def pillar_page(pillar):
 key,title,heading,lead,principles,related=pillar
 demo={"cor":color_demo,"forma":form_demo,"movimento":movement_demo}[key]()
 return f'''<section class="section page-head"><p class="crumb"><a href="/conceitos/">Conceitos</a> / {title}</p><p class="eyebrow">STUDIO NOW / {title.upper()}</p><h1>{heading}</h1><p class="intro">{lead}</p></section>
 <section class="section principle-grid">{"".join(f'<article class="principle"><p class="label">0{i+1} / PRINCÍPIO</p><h2>{h}</h2><p>{p}</p></article>' for i,(h,p) in enumerate(principles))}</section>{demo}
 <section class="section"><div class="section-head"><div><p class="eyebrow">APLICAÇÃO</p><h2>Veja nos projetos.</h2></div><p>O conceito se encontra nas escolhas de direção visual dos estudos.</p></div><div class="gallery">{"".join(new_card(next(s for s in STUDIES if s["slug"]==slug)) for slug in related)}</div><a class="secondary" href="/conceitos/">Ver todos os conceitos →</a></section>'''

_base_detail = detail
def detail(study,next_study):
 result=_base_detail(study,next_study)
 result=result.replace('<h1>'+study["title"]+'</h1><p class="intro">'+study["lead"]+'</p>',f'<h1>{study["title"]}</h1><p class="intro">{study["lead"]}</p><div class="project-brief"><p class="eyebrow">CAMPO DE APLICAÇÃO / CONCEITO</p><p>{study["application"]}</p></div>')
 result=result.replace('</figcaption></figure>','</figcaption><button class="secondary zoom-art" type="button" hidden>Ampliar composição ↗</button></figure>')
 result=result.replace('Composição original de demonstração, construída em CSS.','Composição gráfica original — estudo conceitual.').replace('Variação do mesmo sistema visual; não representa campanha ou cliente.','Segunda composição — variação do mesmo sistema visual.')
 return result

def catalog():
 options=''.join(f'<option value="{esc(x)}">{esc(x.title())}</option>' for x in sorted({s["category"] for s in STUDIES}))
 return f'''<section class="section page-head"><p class="eyebrow">01 / PORTFÓLIO DE CRIAÇÃO</p><h1>Estudos de design.</h1><p class="intro">12 estudos conceituais com composições gráficas originais, processos, paletas, aplicações possíveis e variações.</p></section>
 <section class="section catalog"><div class="catalog-tools" hidden><label>Buscar projetos<input type="search" id="project-search" placeholder="Ex.: embalagem, interface, cor" maxlength="100"></label><label>Área de design<select id="project-category"><option value="all">Todas as áreas</option>{options}</select></label><button type="button" class="secondary" id="clear-filters">Limpar</button></div><p id="project-count" role="status">12 projetos</p>{ALL_CARDS}<div id="project-empty" hidden><h2>Nenhum projeto encontrado</h2><p>Experimente outra área ou termo.</p></div>
 <div class="note"><strong>Sobre as peças:</strong> estudos autorais de portfólio, sem clientes, trabalhos contratados ou campanhas reais.</div></section>
 <section class="section next-strip"><div><p class="eyebrow">EXPERIMENTE</p><h2>Da observação à criação.</h2><p class="intro">Explore como cor, forma e movimento atuam antes de decidir uma direção visual.</p></div><a class="button" href="/conceitos/">Explorar conceitos →</a></section>'''

HOME=HOME.replace('Três maneiras de olhar.','Três maneiras de olhar.').replace('Explore os estudos completos, suas escolhas de composição, paletas e variações.','Os três estudos originais do Studio Now: composição, identidade e ritmo visual.').replace('Ver catálogo de estudos →','Ver os 12 projetos →')
HOME=HOME.replace('<section class="section next-strip"><div><p class="eyebrow">02 / INTERAÇÃO</p>',f'''<section class="section new-projects"><div class="section-head"><div><p class="eyebrow">NOVA COLEÇÃO / 04–12</p><h2>Mais campos de criação.</h2></div><p>Nove novos projetos: da capa de revista ao produto digital, do cartaz à sinalização. A mesma linguagem visual, em aplicações diferentes.</p></div>{EXTRA_CARDS}<a class="secondary" href="/estudos/">Explorar catálogo completo →</a></section>
 <section class="section"><div class="section-head"><div><p class="eyebrow">COMO O DESIGN ATUA</p><h2>Cor, forma e movimento.</h2></div><p>Descubra o raciocínio por trás das composições e experimente cada princípio.</p></div>{pillar_cards()}</section>
 <section class="section next-strip"><div><p class="eyebrow">02 / INTERAÇÃO</p>''',1)
HOME=HOME.replace('Um laboratório visual de design gráfico. Explore como formas, contrastes e ritmos transformam uma composição.','Um estúdio experimental de design gráfico, direção de arte e interfaces. Explore como formas, contrastes e ritmos transformam uma composição.')
ABOUT_PAGE=ABOUT_PAGE.replace('Esta versão utiliza exclusivamente elementos gráficos criados em CSS, sem marcas de terceiros, imagens, fontes externas, vídeos ou áudio.','As doze composições são criações gráficas autorais em HTML/CSS, com estudos de aplicação e variações; sem marcas de terceiros, fontes externas, vídeo ou áudio.').replace('as páginas dos estudos e as variáveis podem ser exploradas no laboratório.','as páginas de doze estudos conceituais; as variáveis podem ser exploradas no laboratório e nas páginas de cor, forma e movimento.')
