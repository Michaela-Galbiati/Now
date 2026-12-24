# Studio Now

Projeto pessoal de Michaela Galbiati sobre design gráfico, cor, formas e movimento. Esta versão modernizada apresenta estudos conceituais derivados dos temas do projeto original: publicidade, cartões, identidade visual e motion design.

As composições desta versão foram criadas em HTML/CSS para demonstração de front-end. Não são trabalhos de clientes reais, marcas de terceiros ou peças comerciais.

## Experiência

- Layout responsivo e navegação por teclado.
- Três estudos visuais ilustrativos construídos em CSS.
- Laboratório interativo de paletas e animação que inicia somente sob ação do usuário.
- Respeito à preferência de movimento reduzido, com botão de animação desabilitado nesse modo.
- Sem fontes externas, mídia, cadastro, rastreamento ou contato comercial.

## Executar

Requer Python 3; não depende de bibliotecas JavaScript:

```bash
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```

Acesse http://localhost:8000.

## Estrutura

- `index.html`: conteúdo e elementos semânticos.
- `portfolio.css`: identidade visual, composições e animações.
- `app.js`: interação de paletas e controle de movimento.
- `scripts/build.py`: exporta apenas a versão estática para `dist/`.
- `tests/smoke.py`: teste no Chromium.

Os materiais visuais, fontes e vídeos históricos continuam preservados no repositório original, mas não são carregados nem incluídos no artefato de publicação.

## Testar

Com o servidor em execução:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

Defina opcionalmente `BASE_URL` ou `CHROMIUM_PATH`.

## Licença

Código sob [MIT](LICENSE). Materiais históricos de terceiros não integram a versão atual e permanecem sujeitos às respectivas condições de uso.
