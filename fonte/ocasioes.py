#!/usr/bin/env python3
# Gera src/s09-roda.html (o ano em uma roda) e src/s10-ocasioes.html (as 20 ocasiões, uma por aba).
# Conteúdo tirado das telas 9 a 30 do PPTX original (TCL · Estratégia de Trade Marketing e Calendário 2027).
# Rodar da raiz: python3 fonte/ocasioes.py && python3 fonte/build.py
import pathlib, math, datetime as dt
R = pathlib.Path(__file__).resolve().parent.parent
S = R / 'src'

P = {  # produtos: arquivo, nome curto
    'p416': ('p416bf.png', 'P416BF'), 'c516': ('c516cdn1.png', 'C516CDN1'), 'c311': ('c311wd.png', 'C311WD'),
    'c312': ('c312wd.png', 'C312WD'), 'save': ('savein.png', 'SaveIN AI'), 'breeze': ('breezein.png', 'BreezeIN AI'),
    'p7l': ('p7l.png', 'TV P7L'), 'c7l': ('c7l.png', 'TV C7L'),
}
CL = {'A': 'a', 'B': 'b', 'C': 'c'}

# n, nome, data (dd/mm ou período), dia, data de posição (para a linha do ano), classe, rótulo da classe,
# título, número, legenda do número, produtos, texto dos produtos, MPDV, preparar e medir, fonte
OC = [
    ('Saldão de janeiro', 'Janeiro', '', '2027-01-08', 'B', 'Seletivo', 'Saldão de janeiro organiza a renovação do estoque',
     'Índice 94 em eletro', 'NIQ/GfK 2025: o menor índice entre as datas medidas em eletro. Serve para girar estoque, não para pico.', ['p416', 'c311'],
     'P416BF e C311WD, conforme saldo elegível. Separar modelos em continuidade dos itens de transição para proteger o posicionamento.',
     'Faixa de vitrine, cartaz A3 e etiqueta de preço por SKU. Explicar tensão, estado do produto e prazo de entrega.',
     'Preparar em dez/26. Medir giro dos itens elegíveis e contribuição depois do incentivo.', 'Fonte: NIQ/GfK, sazonalidade Total Eletro 2025. Confirmar estoque elegível e mix TCL 2027.'),
    ('Verão', 'Jan a mar', '', '2027-01-25', 'B', 'Regional', 'Verão aproxima conforto térmico e refrigeração',
     'R$ 433 mi', 'Venda online de ar-condicionado só entre 26 e 31/12/2025, todas as marcas. Na busca, dezembro é o pico do ano para a categoria.', ['save', 'breeze', 'p416'],
     'SaveIN AI e BreezeIN AI lideram a climatização. P416BF conecta armazenamento e bebidas na rotina de verão.',
     'Display técnico com QR de instalação, testeira de climatização e régua de capacidade. Na geladeira, comunicação interna removível de organização.',
     'Ativar por previsão de temperatura, estoque e agenda de instalação. Medir venda e prazo do serviço.', 'Fontes: Confi/Neotrust, pós-Natal 2025; Google Trends 2023 a 2025; TCL Brasil.'),
    ('Carnaval', '09/02', 'terça', '2027-02-09', 'C', 'Teste local', 'Carnaval abre uma ocasião para receber em casa',
     'Afinidade de ocasião', 'Não há dado público nacional de faturamento da ocasião nesta categoria.', ['c516', 'p416', 'p7l'],
     'C516CDN1 e P416BF para organizar alimentos e bebidas. TVs como apoio para quem acompanha a programação em casa.',
     'Vitrine modular com mensagem de receber, stopper e etiqueta de capacidade. Vídeo curto de organização no totem ou na página do varejista.',
     'Instalar até 25/01. Medir venda dos modelos expostos e evitar sobreposição com o saldão.', 'Fontes: calendário 2027, Time and Date; portfólio TCL Brasil. Afinidade comercial como hipótese.'),
    ('Dia do Consumidor', '15/03', 'segunda', '2027-03-15', 'A', 'Escala', 'Dia do Consumidor abre a primeira campanha de escala',
     'R$ 8,60 bi', 'Venda online realizada de 9 a 15/03/2026, com R$ 1,40 bi só no dia 15. Em eletro, a semana tem índice 109 (NIQ/GfK).', ['p416', 'c311', 'c312', 'c516'],
     'P416BF e C311WD na oferta principal. C312WD e C516CDN1 para comparar benefícios e subir de faixa.',
     'Kit de preço por SKU, faixa de gôndola, vitrine e tabela comparativa. Repetir benefícios, preço e entrega na página digital.',
     'Travar o mix 60 dias antes. Negociar oferta e medir venda incremental, disponibilidade e contribuição.', 'Fontes: Neotrust via Mercado&amp;Consumo, balanço da Semana do Consumidor 2026; NIQ/GfK 2025.'),
    ('Páscoa', '28/03', 'domingo', '2027-03-28', 'C', 'Teste', 'Páscoa dá contexto à organização da cozinha',
     'R$ 3,57 bi', 'Projeção da CNC para o varejo na Páscoa de 2026. A data concentra chocolates e alimentos, não geladeiras.', ['p416', 'c516'],
     'P416BF e C516CDN1. Mostrar organização das compras e uso dos compartimentos, sem tratar a geladeira como presente de Páscoa.',
     'Adesivo interno removível com mapa de organização, cubo expositivo e QR para conteúdo de uso. Enxoval pequeno para redes aderentes.',
     'Ativar depois do Consumidor com troca leve de comunicação. Medir demonstrações e vendas por loja.', 'Fonte: CNC, projeção Páscoa 2026.'),
    ('Dia do Frete Grátis', '28/04', 'quarta', '2027-04-28', 'B', 'Por parceiro', 'Frete pode remover uma barreira à compra',
     'R$ 157 mi', 'Vendas das lojas Nuvemshop de 24 a 30/04/2026. É o recorte da plataforma, não o total do país.', ['p416', 'c312'],
     'Geladeiras e lava e seca nos CEPs elegíveis. Testar subsídio de entrega como alternativa de oferta, com custo e prazo por região.',
     'Cartaz com regiões e condições legíveis, etiqueta com QR para simular o frete e faixa digital equivalente.',
     'Negociar 4 a 6 semanas antes. Medir conversão por CEP e contribuição líquida do subsídio.', 'Fonte: Nuvemshop, Radar D2C, abril de 2026.'),
    ('Dia das Mães', '09/05', 'domingo', '2027-05-09', 'A', 'Escala', 'Dia das Mães pede escolha pessoal',
     'R$ 14,47 bi', 'Projeção da CNC para o varejo em 2026. Em eletro, a semana tem índice 132, o 3º maior entre as datas (NIQ/GfK). Em 2027, o 5.5 vem quatro dias antes.', ['c312', 'p416', 'c516'],
     'C312WD para quem quer renovar a lavanderia. P416BF e C516CDN1 para projetos de cozinha. Opções guiadas pela preferência de quem recebe.',
     'Vitrine de renovação da casa, demonstrador de comandos e comparativo de modelos. Mensagem centrada em escolha e em tempo livre na rotina.',
     'Implantar até 19/04. Medir conversão e mix, sem associar o cuidado da casa só à mãe.', 'Fontes: CNC, Dia das Mães, 06/05/2026; NIQ/GfK 2025.'),
    ('Dia dos Namorados', '12/06', 'sábado', '2027-06-12', 'C', 'Segmentado', 'Dia dos Namorados conecta a casa a dois',
     'R$ 2,84 bi', 'Projeção da CNC para 2026. Na busca, lava e seca sobe 22% na semana da data. Em 2027, o 6.6 vem seis dias antes.', ['p416', 'c311', 'p7l'],
     'P416BF e C311WD para casa nova. TVs como complemento de lazer. Mix escolhido pelo orçamento e pelo espaço.',
     'Vitrine com medidas e usos, cartaz de compra conjunta com preços individuais e QR para guia de instalação.',
     'Trabalhar com redes aderentes em maio. Medir cesta, conversão e contribuição da combinação.', 'Fontes: CNC, Namorados 2026; Google Trends 2023 a 2026.'),
    ('São João', '24/06', 'quinta', '2027-06-24', 'C', 'Regional', 'São João pede relevância regional na execução',
     '24 milhões de pessoas', 'Público estimado nos festejos juninos de 2025. É audiência, não faturamento de varejo. Em 2027, a Copa feminina abre no mesmo dia.', ['c516', 'p416', 'p7l'],
     'C516CDN1 e P416BF para receber e organizar alimentos. TVs como apoio às festas em casa, com seleção pela rede.',
     'Testeira local, móbile leve e comunicação de compartimentos. Visual feito junto com o varejista, sem atrapalhar a leitura do produto.',
     'Negociar praças em abril. Medir venda por loja e comparar com lojas sem a ativação.', 'Fonte: Agência Gov, festas juninas 2025.'),
    ('Inverno', 'Jun a ago', '', '2027-06-04', 'B', 'Por clima', 'Inverno dá protagonismo à rotina da lavanderia',
     'Julho: 2º pico', 'Na busca, lava e seca tem julho como o segundo mês mais forte do ano (índice 118), atrás só de novembro.', ['c312', 'c311', 'save'],
     'C312WD e C311WD lideram. SaveIN AI ou BreezeIN AI quente e frio só nas versões e praças adequadas.',
     'Demonstração de programas e carga, placa comparando lavagem e secagem e QR para tutorial. Explicar os limites do ciclo escolhido.',
     'Treinar em abril e maio. Medir demonstrações, conversão e devoluções por expectativa de uso.', 'Fontes: Google Trends 2023 a 2025; TCL Brasil, C311WD, C312WD e climatização.'),
    ('Copa do Mundo Feminina', '24/06 a 25/07', '', '2027-06-30', 'B', 'Oportunidade', 'O futebol feminino cria uma ocasião brasileira',
     'Brasil é sede em 2027', 'Calendário oficial da FIFA. Não há faturamento de varejo atribuível a esta edição.', ['p7l', 'c7l', 'c516', 'p416'],
     'TVs P7L e C7L lideram a ocasião. C516CDN1 e P416BF conectam alimentos e bebidas para quem recebe em casa.',
     'Ilha de demonstração de imagem, vitrine de convivência e régua comparativa. Conteúdo de demonstração com licença.',
     'Preparar no 1º trimestre. Medir conversão de TV e venda associada, preservando as metas de linha branca.', 'Fonte: FIFA, Copa do Mundo Feminina Brasil 2027.'),
    ('Férias escolares', 'Julho', '', '2027-07-15', 'C', 'Por rede', 'Férias escolares favorecem demonstração em família',
     'Calendário local', 'Não há dado público nacional de faturamento da ocasião nesta categoria.', ['p7l', 'c312'],
     'TVs para lazer e C312WD para a rotina da casa. Não dispersar o foco de refrigeração e lavanderia nas lojas com pouco espaço.',
     'Agenda de demonstração, régua de tamanho de tela e guia de uso da lava e seca. Conteúdo para responsáveis, orientado à compra.',
     'Definir datas por cidade e rede. Medir sessões, interação com vendedor e conversão.', 'Fonte: TCL Brasil, portfólio atual. Confirmar calendário escolar local.'),
    ('Dia dos Pais', '08/08', 'domingo', '2027-08-08', 'B', 'Por categoria', 'Dia dos Pais amplia o lazer em casa',
     'R$ 8,52 bi', 'Projeção da CNC para 2026, todo o varejo. Em 2027, o Dia dos Pais cai no 8.8: oferta e medição precisam ser uma só.', ['p7l', 'c7l', 'c516'],
     'TVs P7L e C7L pela ocasião. C516CDN1 como opção para famílias que planejam renovar a cozinha, sem presumir presente típico.',
     'Vitrine de lazer em casa, demonstração de imagem e painel de capacidade da geladeira. Comparação clara de versões e entrega.',
     'Implantar em julho e revisar estoque depois da Copa feminina. Medir conversão e disponibilidade.', 'Fontes: CNC, Dia dos Pais 2026; Confi/Neotrust, 8.8 de 2026.'),
    ('Dia do Cliente', '15/09', 'quarta', '2027-09-15', 'B', 'Conversão', 'Dia do Cliente reativa quem já pensa em trocar',
     'R$ 203 mi', 'Vendas das lojas Nuvemshop entre 13 e 19/09/2026. É a base da plataforma, não o varejo todo.', ['p416', 'c312'],
     'P416BF e C312WD para interesse já identificado. Ligar conteúdo, disponibilidade e oferta à categoria que a pessoa pesquisou.',
     'Kit leve de preço e benefício, QR por loja e conteúdo na página do produto. Régua de contato só para bases autorizadas.',
     'Preparar em agosto. Medir conversão e contribuição por público, sem contar a mesma venda duas vezes.', 'Fonte: Nuvemshop, Radar D2C, setembro de 2026.'),
    ('Pré-verão', 'Set a out', '', '2027-09-03', 'B', 'Regional', 'Pré-verão antecipa a compra e a instalação',
     'Busca sobe em setembro', 'O interesse por ar-condicionado passa da média do ano em setembro (índice 115) e chega a 156 em novembro.', ['save', 'breeze', 'p416'],
     'SaveIN AI e BreezeIN AI lideram. P416BF conecta a renovação da geladeira antes do calor.',
     'Display de escolha do ambiente e da instalação, placa de tensão e QR para atendimento técnico. Treino de vendedor e do instalador parceiro.',
     'Agir antes do pico de calor. Medir venda, prazo de instalação e cancelamentos por serviço.', 'Fontes: Google Trends 2023 a 2025; TCL Brasil, climatização e P416BF.'),
    ('Dia das Crianças', '12/10', 'terça', '2027-10-12', 'C', 'Apoio', 'Dia das Crianças permite ativar a convivência',
     'R$ 9,27 bi', 'Projeção da CNC para o varejo em 2026. A cesta inclui brinquedos. Em eletro, índice 109 (NIQ/GfK).', ['p7l', 'c7l'],
     'TVs como compra da família, com orientação aos responsáveis. A linha branca apoia o tema da casa, sem protagonismo nacional.',
     'Demonstração para responsáveis, guia de funções e tamanho de tela. Enxoval pequeno, aproveitando o mobiliário existente.',
     'Liberar verba só com plano de rede e estoque. Medir conversão da categoria participante.', 'Fonte: CNC, Dia das Crianças, 06/10/2026.'),
    ('11.11', '11/11', 'quinta', '2027-11-11', 'B', 'Campanha própria', '11.11 já pede objetivo próprio, antes da Black',
     'R$ 3,80 bi', 'Venda online no dia 11/11/2026, o 2º maior dia digital do ano. Eletrodomésticos somaram R$ 460 mi, todas as marcas.', ['p416', 'c311'],
     'Um grupo de SKUs com estoque reservado. P416BF ou C311WD com oferta própria, sem comprometer o pico de 26/11.',
     'Faixa digital, imagem principal e comparativo de atributos. Na loja, só se a rede tiver campanha própria.',
     'Negociar em setembro. Medir compradores novos e quanto foi antecipado da Black, guardando estoque para 26/11.', 'Fonte: Confi/Neotrust, 11.11 de 2026. Confirmar o calendário de cada plataforma.'),
    ('Black Friday', '26/11', 'sexta', '2027-11-26', 'A', 'Escala', 'Black Friday concentra a execução de maior escala',
     'R$ 11,52 bi', 'Projeção da CNC para 2026, com R$ 2,28 bi em móveis e eletro. Em eletro, a semana tem índice 254, o maior entre as datas (NIQ/GfK).', ['p416', 'c311', 'c312', 'c516', 'save'],
     'P416BF e C311WD como candidatos de volume. C312WD e C516CDN1 para subir de faixa. SaveIN AI conforme demanda e serviço.',
     'Kit completo de vitrine, etiqueta por SKU, comparativo e ilha de demonstração. Preço, prazo e estoque iguais no digital.',
     'Negociar em ago/set. Implantar até 08/11. Acompanhar estoque e contribuição por SKU todo dia.', 'Fontes: CNC, Black Friday 2026; NIQ/GfK 2025.'),
    ('Cyber Monday', '29/11', 'segunda', '2027-11-29', 'B', 'Continuidade', 'Cyber Monday converte o interesse com estoque real',
     'R$ 1,99 bi', 'Venda online em 30/11/2026. Em eletro, a semana tem índice 137, a 2ª mais forte entre as datas (NIQ/GfK).', ['p416', 'c312'],
     'SKUs com saldo depois da Black Friday. Retomar intenção e carrinho com conteúdo e entrega atualizados.',
     'Página de oferta com saldo e prazo por CEP, QR de consulta na loja e comunicação só dos modelos disponíveis.',
     'Revisar a operação em 28/11. Medir conversão incremental e cancelamento junto com a janela da Black.', 'Fontes: Neotrust, Cyber Monday 2026; NIQ/GfK 2025.'),
    ('Natal', '25/12', 'sábado', '2027-12-25', 'A', 'Escala', 'Natal conecta receber bem e preparar o verão',
     'R$ 103,70 bi', 'Projeção da CNC para o Natal de 2026, com R$ 7,15 bi em móveis e eletro. Em eletro, a semana fica em 4º (índice 116).', ['c516', 'p416', 'p7l', 'save'],
     'C516CDN1 e P416BF para cozinha e confraternizações. TVs para lazer. SaveIN AI e BreezeIN AI onde há serviço.',
     'Vitrine de casa em uso, guia de organização interna e cartaz com a data limite de entrega. Digital com as mesmas condições.',
     'Implantar até 06/12. Definir corte por CEP e medir entrega no prazo, venda e cancelamento.', 'Fontes: CNC, Natal 2026; NIQ/GfK 2025.'),
]
assert len(OC) == 20

MESES = [
    ('Janeiro', 'i-sol', ['Saldão de estoque elegível', 'Verão e refrigeração', 'Treinamento e execução base']),
    ('Fevereiro', 'i-festa', ['Carnaval: 09/02', 'Liquidações locais (POA, Salvador)', 'Preparação para o Consumidor']),
    ('Março', 'i-carrinho', ['Consumidor: 15/03', 'Páscoa: 28/03', 'Teste de argumento por SKU']),
    ('Abril', 'i-caminhao', ['Frete grátis: 28/04', 'Casa nova como tema contínuo', 'Implantação para Mães']),
    ('Maio', 'i-coracao', ['Mães: 09/05', 'Antecipação do inverno', 'Demonstração de lava e seca']),
    ('Junho', 'i-bola', ['Namorados: 12/06', 'São João: 24/06', 'Copa feminina começa 24/06']),
    ('Julho', 'i-floco', ['Férias escolares por rede', 'Inverno e lavanderia', 'Copa feminina termina 25/07']),
    ('Agosto', 'i-tv', ['Pais e 8.8: 08/08', 'Revisão de mix e estoque', 'Plano conjunto com as redes']),
    ('Setembro', 'i-termometro', ['Cliente: 15/09', 'Pré-verão por praça', 'Treinar instalação e venda']),
    ('Outubro', 'i-presente', ['Crianças: 12/10', 'Testes de oferta e conteúdo', 'Abastecimento da Black Friday']),
    ('Novembro', 'i-etiqueta', ['11.11 com oferta própria', 'Black Friday: 26/11', 'Cyber Monday: 29/11']),
    ('Dezembro', 'i-casa', ['Natal: 25/12', 'Receber em casa e verão', 'Avaliação e reposição para 2028']),
]


def doy(s):
    d = dt.date.fromisoformat(s)
    return (d - dt.date(2027, 1, 1)).days


# ---------- tela 9: a roda do ano ----------
CX = CY = 360
botoes, paineis, pontos = [], [], []
for i, (nome, ic, itens) in enumerate(MESES):
    a = math.radians(-90 + i * 30 + 15)
    x, y = CX + 318 * math.cos(a), CY + 318 * math.sin(a)
    botoes.append(f'<button class="aba mes" style="left:{x - 34:.0f}px;top:{y - 34:.0f}px">{nome[:3]}</button>')
    lis = ''.join(f'<li>{t}</li>' for t in itens)
    paineis.append(f'<div class="painel"><svg class="ic"><use href="#{ic}"/></svg><h3>{nome}</h3><ul>{lis}</ul></div>')
for o in OC:
    a = math.radians(-90 + doy(o[3]) / 365 * 360)
    x, y = CX + 262 * math.cos(a), CY + 262 * math.sin(a)
    pontos.append(f'<i class="pt {CL[o[4]]}" style="left:{x:.0f}px;top:{y:.0f}px" title="{o[0]}"></i>')


def arco(r, a0, a1):
    p = lambda a: (CX + r * math.cos(math.radians(a - 90)), CY + r * math.sin(math.radians(a - 90)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    g = 1 if (a1 - a0) % 360 > 180 else 0
    return f'M{x0:.1f} {y0:.1f} A{r} {r} 0 {g} 1 {x1:.1f} {y1:.1f}'


# estações (hemisfério sul), em graus a partir de 1º de janeiro
EST = [('verao', 'Verão', -10, 78), ('outono', 'Outono', 80, 170), ('inverno', 'Inverno', 172, 262), ('primavera', 'Primavera', 264, 350)]
arcos = ''.join(f'<path class="es {k}" d="{arco(222, a0, a1)}"/>' for k, _, a0, a1 in EST)
rot_es = ''
for k, nome, a0, a1 in EST:
    am = math.radians((a0 + a1) / 2 - 90)
    rot_es += f'<span class="es-rot" style="left:{CX + 238 * math.cos(am):.0f}px;top:{CY + 238 * math.sin(am):.0f}px">{nome}</span>'

roda = f'''<section class="tela escuro s09" data-tela="roda" data-titulo="O ano em uma roda" data-capitulo="4 · O calendário" data-parte="4">
  {{{{marcas escuro|08|O calendário}}}}
  <div class="s09-txt">
    <h2 class="anima d1">O ano inteiro <em>em uma roda</em></h2>
    <p class="lead anima d2">O primeiro semestre combina renovação e rotina. O segundo prepara o pico: a Black Friday começa a ser montada no terceiro trimestre.</p>
    <ul class="s09-leg anima d3"><li><i class="pt a"></i>Escala</li><li><i class="pt b"></i>Afinidade</li><li><i class="pt c"></i>Teste seletivo</li></ul>
    <p class="explica anima d4"><b>Em outras palavras:</b> cada ponto da roda é uma ocasião. Meses com mais de uma ação pedem escolha por canal, para não brigar pela mesma vitrine.</p>
    <p class="clique anima d5"><svg><use href="#i-mao"/></svg>Clique num mês</p>
  </div>
  <div class="s09-roda roda anima zoom d2" data-abas data-min="3800">
    <svg viewBox="0 0 720 720" aria-hidden="true">
      <circle class="r-ext" cx="360" cy="360" r="318"/>
      <circle class="r-pt" cx="360" cy="360" r="262"/>
      {arcos}
      {''.join(f'<path class="div" d="M{CX + 196 * math.cos(math.radians(-90 + i * 30)):.1f} {CY + 196 * math.sin(math.radians(-90 + i * 30)):.1f} L{CX + 284 * math.cos(math.radians(-90 + i * 30)):.1f} {CY + 284 * math.sin(math.radians(-90 + i * 30)):.1f}"/>' for i in range(12))}
    </svg>
    {rot_es}
    {''.join(pontos)}
    <div class="ponteiro" aria-hidden="true"><i></i></div>
    <div class="miolo">{''.join(paineis)}</div>
    {''.join(botoes)}
  </div>
  <p class="fonte">Fontes: calendário civil 2027, FIFA e referências comerciais. Datas de parceiros e lançamentos dependem de confirmação.</p>
  <aside class="roteiro">Esse é o ano inteiro numa roda. Os pontos vermelhos são as quatro datas de escala. Repare que o segundo semestre é onde está o pico: Black Friday e Natal. Por isso a preparação da Black começa em agosto, com mix, estoque e plano com as redes.</aside>
</section>
'''
(S / 's09-roda.html').write_text(roda)

# ---------- tela 10: as 20 ocasiões ----------
linhas = [0, 0, 0]
nos, pns = [], []
ult = [-999, -999, -999]
for k, o in enumerate(OC):
    nome, data, dia, pos, cl, clt, tit, num, numleg, prods, ptxt, mpdv, medir, fonte = o
    x = 2 + doy(pos) / 365 * 96
    # escolhe a fileira mais baixa livre (evita bolinhas encostadas)
    fil = next((f for f in range(3) if x - ult[f] > 3.2), 2)
    ult[fil] = x
    nos.append(f'<button class="aba no {CL[cl]} f{fil}" style="left:{x:.2f}%" title="{nome}"><span>{k + 1}</span></button>')
    imgs = ''.join(f'<img src="assets/produtos/{P[p][0]}" alt="{P[p][1]}">' for p in prods)
    nomes = ' · '.join(P[p][1] for p in prods)
    quando = f'{data}' + (f' · {dia}' if dia else '')
    pns.append(f'''<div class="painel oc-{CL[cl]}">
      <div class="oc-cab"><p class="oc-n">{k + 1:02d} / 20</p><p class="oc-quando">{quando}</p><h3>{nome}</h3><p class="oc-cl {CL[cl]}">{cl} · {clt}</p><p class="oc-tit">{tit}</p></div>
      <div class="oc-num"><b{' class="pal"' if len(num) > 11 and not any(c.isdigit() for c in num[:3]) else ''}>{num}</b><p>{numleg}</p></div>
      <div class="oc-prod"><p class="rot">Produtos em destaque</p><div class="oc-imgs n{len(prods)}">{imgs}</div><p class="oc-nomes">{nomes}</p><p class="txt">{ptxt}</p></div>
      <div class="oc-mpdv"><p class="rot"><svg class="ic"><use href="#i-loja"/></svg>MPDV e ativação</p><p class="txt">{mpdv}</p>
        <p class="rot"><svg class="ic"><use href="#i-relogio"/></svg>Preparar e medir</p><p class="txt">{medir}</p><p class="oc-fonte">{fonte}</p></div>
    </div>''')
meses = ''.join(f'<span style="left:{2 + i / 12 * 96:.2f}%">{m[0][:3]}</span>' for i, m in enumerate(MESES))
ocas = f'''<section class="tela claro s10" data-tela="ocasioes" data-titulo="As 20 ocasiões, uma a uma" data-capitulo="4 · O calendário" data-parte="4">
  {{{{marcas claro|09|O calendário}}}}
  <div class="s10-tit"><h2 class="anima d1">As 20 ocasiões, <em>uma a uma</em></h2><p class="clique anima d2"><svg><use href="#i-mao"/></svg>Clique numa bolinha da linha do ano. Elas também passam sozinhas.</p></div>
  <div class="s10-box" data-abas data-min="7000">
    <div class="oc-linha anima d2"><div class="oc-trilho"><i class="oc-fill"></i></div><div class="oc-meses">{meses}</div>{''.join(nos)}</div>
    <div class="oc-paineis anima d3">{''.join(pns)}</div>
  </div>
  <aside class="roteiro">Aqui está cada ocasião com a mesma ficha: quando é, a classe, o tamanho do momento quando existe dado público, os produtos em destaque, o material de ponto de venda e como preparar e medir. Onde não há número público, a tela diz isso com todas as letras, para ninguém tratar hipótese como dado.</aside>
</section>
'''
(S / 's10-ocasioes.html').write_text(ocas)
print('s09 e s10 gerados')
