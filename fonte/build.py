#!/usr/bin/env python3
# Monta index.html, assets/deck.css e assets/deck.js a partir de src/. Rodar da raiz: python3 fonte/build.py
# Atalho nas telas: {{marcas claro|(03)|Rótulo}}, {{marcas escuro|...}} ou {{marcas vermelho|...}} vira o cabeçalho com as duas marcas.
import pathlib, time, re
R = pathlib.Path(__file__).resolve().parent.parent
S = R / 'src'
v = time.strftime('%Y%m%d%H%M%S')
(R / 'versao.txt').write_text(v + '\n')


def marcas(m):
    tema, num, rot = m.group(1), m.group(2).strip(), m.group(3).strip()
    tcl = 'assets/logos/tcl-vermelho.svg' if tema == 'claro' else 'assets/logos/tcl-branco.svg'
    lab = 'assets/logos/logo-preto.png' if tema == 'claro' else 'assets/logos/logo-branco.svg'
    eb = f'<span class="eyebrow"><b>{num}</b> {rot}</span>' if rot else ''
    return (f'<div class="marcas"><div class="par"><img class="tcl" src="{tcl}" alt="Logo TCL"><span class="x">×</span>'
            f'<img class="lab" src="{lab}" alt="Logo 75 LAB"></div>{eb}</div>')


arquivos = sorted(p.name for p in S.glob('s[0-9]*.html'))
# o número do cabeçalho segue a ordem das telas (a capa não tem número)
telas = ''.join(re.sub(r'\{\{marcas (claro|escuro|vermelho)\|[^|]+\|', lambda m, k=k: '{{marcas ' + m.group(1) + f'|{k:02d}|', (S / f).read_text())
                for k, f in enumerate(arquivos))
telas = telas.replace('{{mapa}}', (S / '_mapa.svg').read_text())
telas = re.sub(r'\{\{marcas (claro|escuro|vermelho)\|([^|]*)\|([^}]*)\}\}', marcas, telas)
shell = (S / 'shell.html').read_text()
html = shell.replace('__TELAS__', telas).replace('__VERSAO__', v)
(R / 'index.html').write_text(html)
css_lista = ['base.css'] + sorted(p.name for p in S.glob('t[0-9]*.css')) + ['celular.css']
css = ''.join((S / f).read_text() for f in css_lista if (S / f).exists())
(R / 'assets/deck.css').write_text(css)
(R / 'assets/deck.js').write_text((S / 'deck.js').read_text())
tudo = html + css + (R / 'assets/deck.js').read_text()
bad = [x for x in ('—', '–') if x in tudo]
n = html.count('<section class="tela')
rot = html.count('<aside class="roteiro"')
print('telas', n, '· roteiros', rot, '· versão', v, '· TRAVESSÃO!' if bad else '· sem travessão')
for m in re.finditer(r'(?:a definir|lorem|TBD|XXX|\[__|\{\{)', html, re.I):
    print('TEXTO PROVISÓRIO:', html[max(0, m.start() - 40):m.end() + 40].replace('\n', ' '))
for m in set(re.findall(r'(?:src|data-amplia|data-src|href)="(assets/[^"?#]+)[^"]*"', html)):
    if not (R / m).exists():
        print('ARQUIVO FALTANDO:', m)
