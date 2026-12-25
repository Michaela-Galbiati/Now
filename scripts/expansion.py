"""New conceptual design studies: all original vectors in the Studio Now palette."""
from html import escape
PALETTE = {
 "lime":("#E7FF98","Lima"),"coral":("#FB8B6D","Coral"),"violet":("#8B6DE0","Violeta"),
 "lilac":("#C3A1F8","Lilás"),"dark":("#23212B","Noite"),"cream":("#FFF7DD","Marfim"),
 "peach":("#F59A69","Pêssego"),"ocean":("#7CD6E5","Oceano"),"purple":("#4D337D","Roxo profundo"),
}
# Each composition is a bespoke, live CSS/vector visual, not an image copied from elsewhere.
VISUALS = {
 "editorial": '<div class="spread book-left"><b>O<br>INTERVALO.</b><i></i><small>ISSUE / 04</small></div><div class="spread book-right"><i></i><b>MENOS<br>RUÍDO.<br>MAIS<br>RITMO.</b><small>01 / 02</small></div>',
 "pack": '<div class="pack-box box-one"><span>pulso.</span><i></i><small>COLEÇÃO / 01</small></div><div class="pack-box box-two"><span>pulso.</span><i></i><small>COLEÇÃO / 02</small></div><div class="pack-box box-three"><span>pulso.</span><i></i><small>COLEÇÃO / 03</small></div>',
 "festival": '<div class="festival-orb"></div><div class="festival-stripe"></div><div class="festival-stair"><i></i><i></i><i></i></div><b>CIDADE<br><em>EM</em><br>TRÂNSITO.</b><small>FESTIVAL VISUAL / CONCEITO</small>',
 "digital": '<div class="device"><div class="device-top"><span>fluxo.</span><span>•••</span></div><div class="device-hero"><b>O DIA<br>EM FOCO.</b><i></i></div><div class="device-tiles"><i></i><i></i><i></i></div><div class="device-bottom"><span>explore</span><b>↗</b></div></div><div class="device phone"><div class="device-top">f.</div><div class="phone-block"><i></i></div><div class="device-tiles"><i></i><i></i></div><small>seu ritmo.</small></div>',
 "motion": '<div class="frame-strip"><div class="motion-frame"><i></i><b>01</b></div><div class="motion-frame"><i></i><b>02</b></div><div class="motion-frame"><i></i><b>03</b></div></div><strong>ENTRA.<br>MUDA.<br>VOLTA.</strong><small>STORYBOARD / 03 QUADROS</small>',
 "sign": '<div class="sign-wall"><div class="sign-board board-a"><b>01</b><span>↗</span><small>ENTRADA</small></div><div class="sign-board board-b"><b>02</b><span>→</span><small>GALERIA</small></div><div class="sign-board board-c"><b>03</b><span>↑</span><small>ESTÚDIO</small></div></div><span class="sign-floor"></span>',
 "pattern": '<div class="pattern-grid">'+''.join(f'<i class="tile t{i%4}"></i>' for i in range(20))+'</div><b>RE.PETE</b><small>SISTEMA MODULAR / 10</small>',
 "data": '<div class="data-board"><small>LEITURA / 11</small><b>DADOS<br>EM FORMA.</b><div class="data-bars"><i></i><i></i><i></i><i></i><i></i></div><div class="data-key"><i></i><span>01</span><i></i><span>02</span><i></i><span>03</span></div></div><div class="data-orbit"></div>',
 "social": '<div class="social-card square-a"><b>FAÇA<br>ESPAÇO.</b><i></i><small>01 / QUADRADO</small></div><div class="social-card square-b"><b>MAIS<br>IDEIA.</b><i></i><small>02 / QUADRADO</small></div><div class="social-card square-c"><b>AGORA.</b><i></i><small>03 / VERTICAL</small></div>',
}
PROJECTS = [
 ("intervalo-editorial","Intervalo editorial","PUBLICAÇÃO · DESIGN EDITORIAL","editorial",["coral","lilac","dark","cream"],
 "Um encarte cultural imaginário sobre pausas, espaços vazios e escolhas tipográficas. A composição trata a leitura como um percurso entre duas páginas.",
 "Publicação impressa e versão digital de uma revista cultural; capa, abertura de capítulo e grade interna.",
 ["A margem larga dá respiro à tipografia pesada.", "Blocos coral e lilás conectam páginas distintas.", "O contraste entre texto e espaço vazio cria pausas de leitura."],
 ["Construir uma grade de colunas e margens.", "Definir os tamanhos de manchete, subtítulo e corpo.", "Comparar aberturas com pesos visuais diferentes."],
 "Na versão alternativa, a abertura troca a distribuição da cor entre as páginas. A leitura permanece contínua, mas o destaque migra para o outro lado."),
 ("pulso-embalagens","Pulso — coleção de embalagens","PRODUTO · EMBALAGEM","pack",["lime","coral","purple","dark"],
 "Três embalagens conceituais formam uma família por meio de um símbolo repetido, tipografia curta e variações cromáticas.",
 "Sistema de embalagens para uma coleção fictícia, com identificação de variantes e consistência na exposição em conjunto.",
 ["A cor diferencia versões sem alterar a estrutura da marca.", "A mesma forma circular cria reconhecimento.", "As diferenças de proporção mostram como a identidade se adapta ao volume."],
 ["Fixar a hierarquia de marca e variante.", "Desenvolver três aplicações com a mesma grade.", "Avaliar legibilidade conjunta e individual."],
 "O rearranjo reúne os volumes em uma linha mais regular: muda a apresentação, não o sistema de identidade."),
 ("cidade-em-transito","Cidade em trânsito","CULTURA · CAMPANHA VISUAL","festival",["coral","purple","lime","cream"],
 "Identidade conceitual de um festival de artes gráficas, em que o movimento da cidade inspira diagonais, formas que se cruzam e cartazes em grande escala.",
 "Campanha de evento fictício; cartazes, sinalização e peças de comunicação digital.",
 ["A diagonal estabelece direção e sensação de deslocamento.", "Círculos e degraus repetem o ritmo urbano.", "A headline de alto contraste mantém a leitura mesmo diante de múltiplos elementos."],
 ["Escolher uma metáfora visual de fluxo.", "Construir o cartaz em torno de uma direção dominante.", "Testar a mesma linguagem em formatos verticais e horizontais."],
 "A segunda peça troca a diagonal ascendente por um gesto invertido. A campanha mantém as cores e a ênfase tipográfica."),
 ("fluxo-interface","Fluxo — interface digital","PRODUTO DIGITAL · UI/UX","digital",["lime","lilac","purple","dark"],
 "Uma interface conceitual de organização pessoal com módulos visuais, cartões e ações claras, adaptada a telas largas e pequenas.",
 "Design de produto digital: tela inicial responsiva, navegação, componentes e estados visuais.",
 ["A cor de acento indica ações que precisam de atenção.", "Módulos repetidos reforçam previsibilidade e consistência.", "A versão móvel reorganiza conteúdo em uma sequência vertical."],
 ["Definir informações principais e secundárias.", "Criar componentes reutilizáveis, com rótulos e áreas de ação.", "Comparar a mesma hierarquia em dois tamanhos de tela."],
 "Na variação, os módulos ganham outro destaque cromático e a tela principal troca a posição de duas áreas. A linguagem permanece reconhecível."),
 ("entra-muda-volta","Entra. Muda. Volta.","MOTION DESIGN · STORYBOARD","motion",["peach","lime","purple","dark"],
 "Um storyboard visual em três estágios explica como o movimento pode comunicar começo, transformação e conclusão sem depender de áudio.",
 "Vinheta abstrata para abertura de conteúdo digital; três quadros da composição e sequência controlada no laboratório.",
 ["O primeiro quadro apresenta uma forma isolada.", "O segundo altera sua posição e proporção para sugerir transformação.", "O último resolve o gesto. A diferença entre os quadros permite ler o ritmo."],
 ["Escolher o ponto inicial e final do gesto.", "Planejar um estado intermediário e uma duração.", "Testar uma alternativa estática para usuários que preferem reduzir movimento."],
 "A segunda leitura altera a ordem cromática dos quadros. O ritmo percebido muda mesmo quando a geometria básica é a mesma."),
 ("orienta-sinalizacao","Orienta — sistema de sinalização","DESIGN ESPACIAL · WAYFINDING","sign",["lime","coral","lilac","dark"],
 "Um sistema visual imaginário para orientar visitantes em espaços culturais, usando numeração, setas e texto em conjunto.",
 "Sinalização de uma galeria conceitual, aplicada a placas de direção e mapas de ambientes.",
 ["Número, palavra e seta não dependem apenas da cor.", "A repetição do formato facilita o reconhecimento.", "As placas usam alto contraste e leituras curtas para comunicação à distância."],
 ["Mapear destinos e decisões de percurso.", "Definir hierarquias para nome, direção e numeração.", "Testar a leitura dos símbolos isolados e em conjunto."],
 "A segunda configuração privilegia alinhamento e ordem vertical. O sistema orienta pela combinação de formas, texto e posição."),
 ("repete-padroes","Re.pete — padrões modulares","DESIGN DE SUPERFÍCIE · SISTEMA","pattern",["lime","coral","lilac","dark"],
 "Um repertório de módulos geométricos que pode gerar padrões para papelaria, superfícies, interfaces e materiais gráficos.",
 "Padrão para aplicações de superfície; coleção de módulos e variação de orientação.",
 ["Um número pequeno de módulos produz várias combinações.", "Rotação e repetição mantêm unidade sem criar monotonia.", "A sequência de tons estabelece grupos e contrastes."],
 ["Desenhar módulos dentro de uma proporção comum.", "Combinar espelhamento, repetição e rotação.", "Analisar o padrão isolado e em uma superfície extensa."],
 "A variação gira os arcos e altera a ordem dos módulos. A sensação geral muda porque repetição e intervalo influenciam o ritmo."),
 ("dados-em-forma","Dados em forma","INFORMAÇÃO · VISUALIZAÇÃO","data",["ocean","lime","purple","dark"],
 "Uma peça visual que investiga a relação entre proporção, escala e compreensão de conjuntos de dados ilustrativos.",
 "Conceito de relatório visual e painel de informação; barras, legenda e organização de títulos. Os valores não representam dados reais.",
 ["A altura das barras expressa diferenças relativas em um exemplo ilustrativo.", "Rótulos e legenda ajudam a identificar grupos sem depender só da cor.", "Espaçamento e títulos separam mensagem principal de detalhes."],
 ["Identificar a comparação que o leitor precisa fazer.", "Escolher uma forma proporcional e uma ordem consistente.", "Evitar ornamentos que prejudiquem a leitura da escala."],
 "A composição alternativa reorganiza as barras na direção visual oposta. O caso mostra a importância de não confundir decoração e codificação de informação."),
 ("agora-social","Agora — peças para redes","COMUNICAÇÃO · SISTEMA DIGITAL","social",["coral","lime","lilac","dark"],
 "Três peças conceituais com mensagens curtas mostram como uma campanha pode ser consistente em formatos digitais diferentes.",
 "Sistema de peças para publicação quadrada, vertical e sequência de cards, sem representar uma campanha comercial real.",
 ["O texto principal ocupa sempre uma região dominante.", "Formas e cores dão continuidade entre formatos.", "A peça vertical reacomoda as proporções sem cortar informações essenciais."],
 ["Definir uma mensagem por peça.", "Escolher elementos recorrentes de identidade.", "Reorganizar a composição para cada formato e conferir a leitura."],
 "A variação modifica a distribuição dos cards simulando outra apresentação. Cada formato conserva as mesmas regras gráficas."),
]

def visual(key, alt=False):
 return f'<div class="visual new-art art-{key}{" art-variant" if alt else ""}">{VISUALS[key]}</div>'

NEW_STUDIES=[]
for i,(slug,title,tag,key,pal,lead,application,choices,process,note) in enumerate(PROJECTS,4):
 NEW_STUDIES.append({"slug":slug,"title":title,"tag":f"{i:02} / {tag}","lead":lead,"visual":visual(key),"palette":[PALETTE[k] for k in pal],"choices":choices,"process":process,"variation":visual(key,True),"note":note,"application":application,"category":tag.split(" · ")[0]})

PILLARS = [
 ("cor","Cor","A cor organiza a leitura.","Lima, coral, lilás e violeta são cores da identidade original do Studio Now. Neste espaço, podemos variar proporções, combinações e contraste sem trocar a família visual.",
 [("Contraste","Destaca a mensagem principal e separa figura de fundo. Não é apenas uma diferença de matiz: luminosidade e escala também mudam a leitura."),
 ("Hierarquia","Uma cor de acento direciona a atenção para uma ação ou palavra; o uso excessivo de destaques faz com que todos concorram."),
 ("Contexto","Associações culturais e pessoais variam. Cor não produz uma emoção universal e deve ser avaliada em conjunto com texto, forma e público.")],
 ["ritmo-de-cor","pulso-embalagens","fluxo-interface"]),
 ("forma","Forma","A forma constrói o percurso do olhar.","Círculos, retângulos, diagonais e módulos podem estabelecer pontos de atenção, alinhamentos e repetições. Sua interpretação depende de escala, contexto e relação entre elementos.",
 [("Figura e fundo","Uma forma só se destaca em relação ao espaço ao redor. O espaço vazio é parte ativa da composição."),
 ("Proporção","Dimensões relativas ajudam a criar hierarquia; quando tudo possui o mesmo peso, pode ficar difícil perceber o que é mais importante."),
 ("Repetição","Módulos recorrentes criam continuidade; pequenas alterações introduzem variedade e ajudam a organizar o ritmo.")],
 ["forma-em-foco","uma-marca-varias-formas","repete-padroes"]),
 ("movimento","Movimento","O movimento dá tempo à forma.","Em interfaces e peças digitais, animações podem tornar transições compreensíveis, evidenciar relações e criar ritmo. Não precisam estar presentes o tempo todo.",
 [("Ritmo","A duração e o intervalo entre eventos estabelecem a cadência percebida. A mesma trajetória pode sugerir suavidade ou impulso conforme a velocidade."),
 ("Continuidade","Uma transição bem planejada ajuda a reconhecer de onde algo veio e para onde foi."),
 ("Acessibilidade","Animações devem ter propósito, controles quando necessário e alternativas que respeitem a preferência por movimento reduzido.")],
 ["entra-muda-volta","cidade-em-transito","fluxo-interface"])
]
