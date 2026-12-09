# TCL × 75 LAB · Calendário sazonal e estratégia de trade marketing 2027

Apresentação em HTML feita a partir do deck "TCL · Estratégia de Trade Marketing e Calendário 2027" (46 slides), reorganizada em 29 telas com começo, meio e fim: para onde vamos, por quê, a estratégia, o calendário, como executar e o que teremos. Montada em 08/12/2026 e atualizada em 09/12/2026 com o paper de pesquisa "Calendário do varejo brasileiro" (quatro réguas das datas, online x loja, Google Trends, regiões e liquidações locais, números CNC 2026).

## Abrir

- Publicada: https://projetos.75lab.com.br/tcl-trade-2027/ (repositório público caiquebecker75/tcl-trade-2027, GitHub Pages na main). Para atualizar: build, commit e push. A página recarrega sozinha quando entra versão nova (`versao.txt`).
- Local: abrir `index.html` no navegador. Setas ou clique avançam; `M` abre o sumário; `N` mostra o roteiro de fala; `Home` e `End` vão para a primeira e a última tela.
- PDF: `tcl-75lab-trade-2027.pdf` (73 páginas: capa com QR e link, mais uma página por tela e por aba).

## Estrutura

| Pasta | O que tem |
|---|---|
| `src/` | Uma tela por arquivo (`s01-capa.html` a `s27-fim.html`, mais `s04b-canal.html` e `s11b-busca.html`) e o CSS de cada uma (`t01.css` a `t27.css`, `t04b.css`, `t11b.css`); o número no cabeçalho de cada tela é automático, pela ordem dos arquivos; `shell.html` (moldura, fio da reunião, cortina, ícones `#i-*`), `base.css`, `deck.js` e `_mapa.svg` (mapa do Brasil por região) |
| `fonte/` | `build.py` (monta tudo), `ocasioes.py` (dados das 20 ocasiões e dos 12 meses; gera s09 e s10), `busca.py` (Google Trends; gera s11b a partir de `busca-perfil.json`), `gerar-pdf.mjs`, `sobreposicao.mjs`, `miniaturas.mjs`, `celular.mjs`, `fotos.mjs` |
| `assets/` | Gerado pelo build (`deck.css`, `deck.js`) e imagens: `logos/` (TCL oficial em branco e vermelho, 75 LAB), `produtos/` (recortes dos produtos do site TCL Brasil), `img/` (banner da P416BF e QR) |
| `material/` | Deck original recebido. Fora do repositório |

## Editar e montar

1. Editar a tela em `src/sNN-*.html` e o CSS em `src/tNN.css`. O cabeçalho com as marcas é o atalho `{{marcas claro|NN|Rótulo}}` (também `escuro` e `vermelho`); o mapa entra com `{{mapa}}`.
2. Ocasiões e meses: mudar em `fonte/ocasioes.py` e rodar `python3 fonte/ocasioes.py` antes do build. A tela de busca sai de `python3 fonte/busca.py`.
3. Rodar da raiz: `python3 fonte/build.py`. Ele monta `index.html`, `assets/deck.css`, `assets/deck.js` e `versao.txt`, e avisa se houver travessão, texto provisório ou imagem faltando.
4. Conferir: `node fonte/sobreposicao.mjs "file://$PWD/index.html" <pasta>` (texto sobre texto ao vivo, tela a tela e aba a aba).
5. PDF: `PAGINA=index.html node fonte/gerar-pdf.mjs "file://$PWD/"`.

## Identidade

- Vermelho do site TCL (#E64C3D), preto, branco e o azul profundo das cenas de produto.
- O site da TCL usa Gotham (TCLSans-Unity); aqui entra a Montserrat, a gratuita mais próxima.
- Logotipo: arquivo oficial da navegação do site TCL Brasil, sem redesenho.
- Produtos: imagens do site TCL Brasil, recortadas sem corte do produto.
- Mapa: Raphael Lorenzeto de Abreu, Wikimedia Commons, CC BY 2.5.

## Pendências com a TCL

- Manual de marca e KV corporativo oficiais.
- Mix 2027, histórico de sell-out, contas e verba (as metas e a divisão de verba são hipóteses de trabalho).
- Datas e participação em eventos B2B de 2027.
