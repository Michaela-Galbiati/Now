# Studio Now · Cor, forma e movimento

Projeto de portfólio de Michaela Galbiati, um estúdio experimental de design, direção de arte, identidade visual e interface. A edição ampliada preserva as cores, padrões, composição principal, três estudos originais e o laboratório da versão anterior. Acrescenta nove projetos conceituais com peças visuais originais, paletas, variações e descrição da aplicação possível.

## O que explorar
- **12 projetos**: três estudos originais; editorial, embalagem, campanha cultural, UI/UX, storyboard de motion, sinalização, padrões, informação visual e comunicação digital.
- **Cor, forma e movimento:** três páginas com princípios de design, aplicações nos estudos e experimentos locais (razão de contraste, composição e sequência de movimento).
- **Laboratório original:** paletas Solar, Violeta e Oceano, composições, velocidade, comparação A/B e pausa.
- Catálogo com busca e filtros; modal de ampliação das composições e controles acessíveis por teclado.
- A animação do laboratório e da sequência de demonstração inicia somente sob ação do visitante; também respeita a preferência de movimento reduzido.
- Todas as peças são estudos de portfólio, sem atribuir clientes ou campanhas reais. Gráficos de informação usam proporções ilustrativas, não dados reais.

## Executar e testar
```sh
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
# Em outro terminal
pip install playwright
playwright install chromium
python3 tests/smoke.py
```

20 páginas independentes, incluindo as rotas anteriores. `/estudos/` contém o catálogo de 12 projetos, `/conceitos/` reúne os três princípios, `/laboratorio/` e `/sobre/` mantêm suas finalidades. Os visuais originais e os novos são código responsivo em HTML/CSS. Não há áudio, vídeo, fontes externas, rastreamento ou envio de dados. O build copia exclusivamente recursos revisados; mídias históricas permanecem fora da publicação.

`scripts/expansion.py` concentra os novos estudos e a estrutura de conceitos, `scripts/content.py` preserva a base original e compõe as páginas. `portfolio.css` preserva os estilos anteriores e amplia o catálogo. Código sob [MIT](LICENSE).
