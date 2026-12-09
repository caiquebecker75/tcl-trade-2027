#!/usr/bin/env python3
# Gera src/s11b-busca.html: o que o Google Trends mostra sobre quando a busca sobe.
# Dados: paper "Calendário do varejo brasileiro" (09/12/2026), tabelas 11, 12, 13, 17 e 18.
# busca-perfil.json = perfil sazonal médio 2023 a 2025 (média do ano = 100), calculado da tabela 17.
# Rodar da raiz: python3 fonte/busca.py && python3 fonte/build.py
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
perfil = json.loads((R / 'fonte/busca-perfil.json').read_text())

TERMOS = [('TV', 'Smart TV'), ('Soundbar', 'Soundbar'), ('Monitor', 'Monitor gamer'), ('AC', 'Ar-condicionado'),
          ('Geladeira', 'Geladeira'), ('Lava/seca', 'Lava e seca'), ('Smartph.', 'Smartphone'), ('Tablet', 'Tablet')]
MESES = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']

# variação mediana na semana de referência (tabelas 12 e 18); Mães e Pais: semana anterior
DATAS = ['Consumidor', 'Mães', 'Namorados', 'Pais', '11.11', 'Black Friday', 'Cyber Monday']
SEM = {
    'TV': [-4.3, 9.7, 2.6, -2.0, 36.9, 104.7, 29.3], 'Soundbar': [0.9, 6.7, 12.3, 1.2, 52.3, 127.4, 56.2],
    'Monitor': [-3.8, 4.3, 3.1, 4.8, 40.4, 91.9, 27.9], 'AC': [-12.7, -29.4, -15.9, 8.0, -9.8, 64.0, 37.0],
    'Geladeira': [-4.3, -3.9, -9.0, 2.5, 23.0, 44.8, 15.2], 'Lava/seca': [4.3, 8.3, 22.2, -11.7, 21.7, 87.1, 7.5],
    'Smartph.': [-0.2, 12.7, -3.2, 1.8, 17.8, 60.1, 14.0], 'Tablet': [3.5, -9.8, -6.9, 8.8, 9.4, 30.4, 15.9],
}

# antecedência do gatilho na Black Friday (tabela 13), traduzida para 2027 (BF em 26/11)
# semanas: 0 = 31/10 a 06/11, 1 = 07 a 13/11, 2 = 14 a 20/11, 3 = 21 a 27/11 (semana da BF)
ANTE = [('Soundbar', 0, 1, '4 de 4 anos', '+127%', 'firme'), ('Monitor gamer', 0, 1, '4 de 4 anos', '+92%', 'firme'),
        ('Smart TV', 0, 2, '4 de 4 anos, data varia', '+105%', ''), ('Lava e seca', 0, 2, '3 de 4 anos, data varia', '+87%', ''),
        ('Ar-condicionado', 0, 2, '2 de 4 anos, o calor muda', '+64%', 'fraco'), ('Geladeira', 2, 2, '3 de 4 anos', '+45%', 'firme')]
SEMANAS = ['31/10 a 06/11', '07 a 13/11', '14 a 20/11', '21 a 27/11']


def cor_idx(v):  # perfil: 100 = média do ano
    if v >= 100:
        a = min(1, (v - 100) / 50)
        return f'background:rgba(230,76,61,{0.1 + a * 0.9:.2f})' + (';color:#fff' if a > .55 else '')
    a = min(1, (100 - v) / 45)
    return f'background:rgba(27,58,82,{0.05 + a * 0.35:.2f})'


def cor_var(v):
    if v >= 0:
        a = min(1, v / 80)
        return f'background:rgba(230,76,61,{0.08 + a * 0.92:.2f})' + (';color:#fff' if a > .6 else '')
    a = min(1, -v / 30)
    return f'background:rgba(27,58,82,{0.06 + a * 0.4:.2f})'


def fmt(v):
    s = f'{v:+.0f}%'.replace('-', '−')
    return '0%' if s in ('+0%', '−0%') else s


cab1 = ''.join(f'<span>{m}</span>' for m in MESES)
lin1 = ''
for r, (k, nome) in enumerate(TERMOS):
    cs = ''.join(f'<i style="{cor_idx(v)};--c:{c}">{v:.0f}</i>' for c, v in enumerate(perfil[k]))
    lin1 += f'<div class="hm-l"><b>{nome}</b>{cs}</div>'
cab2 = ''.join(f'<span>{d}{"¹" if d in ("Mães", "Pais") else ""}</span>' for d in DATAS)
lin2 = ''
for r, (k, nome) in enumerate(TERMOS):
    cs = ''.join(f'<i style="{cor_var(v)};--c:{c}">{fmt(v)}</i>' for c, v in enumerate(SEM[k]))
    lin2 += f'<div class="hm-l"><b>{nome}</b>{cs}</div>'
lin3 = ''
for k, (nome, a, b, anos, w0, cl) in enumerate(ANTE):
    lin3 += (f'<div class="an-l {cl}" style="--k:{k}"><b>{nome}<small>{anos}</small></b>'
             f'<div class="an-tr"><i style="--a:{a};--b:{b}"></i></div><em>{w0}</em></div>')
sem = ''.join(f'<span class="{"bf" if i == 3 else ""}">{s}</span>' for i, s in enumerate(SEMANAS))

html = f'''<section class="tela claro s11b" data-tela="busca" data-titulo="Quando a busca acorda" data-capitulo="4 · O calendário" data-parte="4">
  {{{{marcas claro|11|O calendário}}}}
  <div class="s11b-box" data-abas data-min="7500">
    <div class="s11b-txt">
      <h2 class="anima d1">A busca avisa <em>quando o cliente acorda</em></h2>
      <p class="lead anima d2">Google Trends de oito produtos da TCL, de 2023 a novembro de 2026. Novembro é o mês mais forte para seis deles.</p>
      <p class="clique anima d3"><svg><use href="#i-mao"/></svg>Clique numa leitura</p>
      <div class="s11b-abas anima d3">
        <button class="aba"><svg class="ic"><use href="#i-calendario"/></svg><span><b>Mês a mês</b>Em que mês cada busca sobe</span></button>
        <button class="aba"><svg class="ic"><use href="#i-sobe"/></svg><span><b>Semana da data</b>Quanto sobe perto de cada data</span></button>
        <button class="aba"><svg class="ic"><use href="#i-relogio"/></svg><span><b>Antecedência 2027</b>Quando a Black Friday começa na busca</span></button>
      </div>
      <p class="explica anima d5"><b>Em outras palavras:</b> Black Friday e 11.11 acendem quase todas as buscas. Áudio e monitor acordam três semanas antes da Black; geladeira, uma. Conteúdo, preço e estoque precisam estar no ar antes disso.</p>
    </div>
    <div class="s11b-graf anima dir d4">
      <div class="painel">
        <p class="rot">Interesse de busca por mês · média de 2023 a 2025 · média do ano = 100</p>
        <div class="hm m12"><div class="hm-c"><b></b>{cab1}</div>{lin1}</div>
        <p class="s11b-leit"><b>Leitura:</b> ar-condicionado tem o pico em dezembro (164) e já sobe em setembro. Lava e seca tem um segundo pico em julho (118), no inverno. TV, soundbar e monitor também crescem em julho.</p>
      </div>
      <div class="painel">
        <p class="rot">Variação na semana da data contra oito a cinco semanas antes · mediana de 2023 a 2026</p>
        <div class="hm m7"><div class="hm-c"><b></b>{cab2}</div>{lin2}</div>
        <p class="s11b-leit"><b>Leitura:</b> Black Friday e 11.11 acendem quase tudo. No Dia das Mães e no Dia dos Pais, as buscas genéricas quase não se mexem. Lava e seca sobe 22% na semana dos Namorados. <small>¹ semana anterior à data</small></p>
      </div>
      <div class="painel">
        <p class="rot">Black Friday 26/11/2027 · semanas em que a busca acelerou nos anos anteriores</p>
        <div class="an"><div class="an-c"><b></b><div class="an-sem">{sem}</div><em>Na semana</em></div>{lin3}
          <div class="an-acao"><span style="--x:0"><svg class="ic"><use href="#i-play"/></svg>Conteúdo e preço no ar até 30/10</span><span style="--x:1.15"><svg class="ic"><use href="#i-loja"/></svg>Kit na loja até 08/11</span></div>
        </div>
        <p class="s11b-leit"><b>Leitura:</b> a regra é duas semanas seguidas pelo menos 20% acima da base. O padrão do passado orienta a preparação, mas não garante que se repita em 2027.</p>
      </div>
    </div>
  </div>
  <p class="fonte">Fonte: Google Trends, Brasil, Pesquisa na Web, 01/01/2023 a 30/11/2026, termos sem marca, extração e cálculos do paper Calendário do varejo brasileiro, 09/12/2026. Índice relativo de cada termo: não mede volume de buscas nem vendas, e não compara um produto com outro.</p>
  <aside class="roteiro">Aqui entra um dado novo: o histórico de busca no Google de oito produtos que a TCL vende. Mês a mês, novembro acende quase tudo, ar-condicionado tem o pico em dezembro e lava e seca tem um segundo pico em julho. Perto das datas, Black Friday e 11.11 movem quase todas as buscas, enquanto Mães e Pais quase não mexem nos termos genéricos. E na antecedência: soundbar e monitor começam a subir três semanas antes da Black, geladeira uma semana antes. Para 2027, isso quer dizer conteúdo e preço no ar até 30 de outubro.</aside>
</section>
'''
(R / 'src/s11b-busca.html').write_text(html)
print('s11b gerado')
