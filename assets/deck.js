(function(){
  'use strict';
  const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
  const html=document.documentElement,stage=$('#stage'),telas=$$('.tela'),prog=$('#prog i'),cont=$('#cont'),fala=$('#fala'),sum=$('#sumario'),caixa=$('#caixa');
  const modoPdf=new URLSearchParams(location.search).has('pdf');
  if(modoPdf)html.classList.add('pdf');
  const total=telas.length,dd=n=>String(n).padStart(2,'0');let atual=-1,verFala=false;

  /* palco fixo 1600x900 escalado para caber na janela (no celular deitado também) */
  function escala(){stage.style.transform='scale('+Math.min(innerWidth/1600,innerHeight/900)+')';}
  addEventListener('resize',escala);addEventListener('orientationchange',escala);escala();

  /* números que contam: data-conta="72.71" data-casas="2" */
  function contar(el){
    const alvo=parseFloat(el.dataset.conta),casas=+el.dataset.casas||0,fmt=v=>v.toLocaleString('pt-BR',{minimumFractionDigits:casas,maximumFractionDigits:casas});
    if(modoPdf){el.textContent=fmt(alvo);return;}
    const t0=performance.now();(function p(t){const f=Math.min(1,(t-t0)/1300);el.textContent=fmt(alvo*(1-Math.pow(1-f,3)));if(f<1)requestAnimationFrame(p);})(t0);
  }

  /* abas com temporizador: abrem sozinhas, uma por vez, com tempo pelo tamanho do texto; o primeiro clique de verdade para tudo */
  const grupos=$$('[data-abas]').map(g=>{
    const bts=$$('.aba',g),pns=$$('.painel',g);
    const st={g,bts,pns,i:0,timer:null,parado:false};
    function mostra(i){st.i=i;g.dataset.on=i;bts.forEach((b,k)=>{b.classList.toggle('on',k===i);b.style.setProperty('--t','0s');b.classList.remove('corre');});pns.forEach((p,k)=>p.classList.toggle('on',k===i));
      pns[i]&&pns[i].querySelectorAll('[data-conta]').forEach(contar);g.dispatchEvent(new CustomEvent('aba',{detail:i}));}
    st.mostra=mostra;
    st.agenda=function(){clearTimeout(st.timer);if(st.parado||modoPdf)return;
      const txt=(pns[st.i]&&pns[st.i].textContent||'').trim().split(/\s+/).length;const ms=Math.max(+g.dataset.min||4500,Math.min(13000,txt*250));
      const b=bts[st.i];if(b){b.style.setProperty('--t',ms+'ms');void b.offsetWidth;b.classList.add('corre');}
      st.timer=setTimeout(()=>{mostra((st.i+1)%bts.length);st.agenda();},ms);};
    st.para=function(){st.parado=true;clearTimeout(st.timer);bts.forEach(b=>b.classList.remove('corre'));g.classList.add('parado');};
    bts.forEach((b,k)=>{if(!b.querySelector('.barra')){const s=document.createElement('i');s.className='barra';b.appendChild(s);}
      b.addEventListener('click',e=>{e.stopPropagation();st.para();mostra(k);});});
    mostra(0);return st;
  });
  function iniciaTimers(t){grupos.forEach(st=>{if(t.contains(st.g)&&!st.parado){st.mostra(0);st.agenda();}else clearTimeout(st.timer);});}
  telas.forEach(t=>t.addEventListener('pointerdown',()=>grupos.forEach(st=>{if(t.contains(st.g))st.para();})));

  /* PDF: uma página por botão (fonte/gerar-pdf.mjs) */
  window.__pdfEstados=function(){const t=telas[atual];const st=grupos.find(s=>t.contains(s.g));return st?st.bts.length:0;};
  window.__pdfEstado=function(k){const t=telas[atual];grupos.filter(s=>t.contains(s.g)).forEach(st=>{st.para();st.mostra(Math.min(k,st.bts.length-1));});};

  const wipe=$('#wipe');let trocando=false;
  function ir(n){
    n=Math.max(0,Math.min(total-1,n));if(n===atual||trocando)return;
    if(atual<0||modoPdf||matchMedia('(prefers-reduced-motion:reduce)').matches){troca(n);return;}
    trocando=true;const cap=telas[n].classList.contains('cap');
    wipe.classList.remove('vai','capitulo');void wipe.offsetWidth;wipe.classList.toggle('capitulo',cap);wipe.classList.add('vai');
    const cobre=cap?520:390,sai=cap?1150:860;
    setTimeout(()=>{troca(n,sai-cobre-120);},cobre);
    setTimeout(()=>{wipe.classList.remove('vai');trocando=false;},sai);
  }
  window.__ir=ir;
  /* a tela aparece por baixo da cortina e só anima quando a cortina sai */
  function troca(n,espera){
    const ant=atual>=0?telas[atual]:null;
    if(ant){ant.classList.remove('ativa','visivel');ant.classList.add('saindo');setTimeout(()=>ant.classList.remove('saindo'),700);}
    atual=n;const t=telas[n];
    if(espera>0){t.classList.add('visivel');setTimeout(()=>{if(atual===n)entra(t);},espera);}else entra(t);
    prog.style.width=((n+1)/total*100)+'%';cont.textContent=dd(n+1)+' / '+dd(total);
    $('#ant').disabled=n===0;$('#prox').disabled=n===total-1;
    html.dataset.fundo=t.classList.contains('vermelho')?'vermelho':(t.classList.contains('escuro')||t.classList.contains('preto')?'escuro':'claro');
    $$('#sumLista button').forEach(b=>b.classList.toggle('atual',+b.dataset.i===n));
    history.replaceState(null,'','#'+(n+1));mostrarFala();marcaFio(t);
  }
  function marcaFio(t){const p=+(t.dataset.parte||0);$$('#fio li').forEach(li=>{const k=+li.dataset.p;li.classList.toggle('on',k===p);li.classList.toggle('feito',k<p);});$('#fio').classList.toggle('some',!p);}
  function entra(t){
    t.classList.remove('visivel');t.classList.add('ativa');
    t.querySelectorAll('[data-conta]').forEach(el=>{if(!el.closest('.painel'))contar(el);});
    iniciaTimers(t);
  }
  function mostrarFala(){const r=telas[atual].querySelector('aside.roteiro');fala.textContent=r?r.textContent.trim():'';fala.classList.toggle('on',verFala&&!!fala.textContent);}

  $('#ant').addEventListener('click',e=>{e.stopPropagation();ir(atual-1);});
  $('#prox').addEventListener('click',e=>{e.stopPropagation();ir(atual+1);});
  const alvo=v=>{const k=telas.findIndex(t=>t.dataset.tela===v);return k>=0?k:+v;};
  $$('[data-ir]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();ir(alvo(b.dataset.ir));}));
  addEventListener('hashchange',()=>{const n=parseInt(location.hash.slice(1),10);if(!isNaN(n))ir(n-1);});

  /* sumário (tecla M) */
  const lista=$('#sumLista');let cap='';
  telas.forEach((t,i)=>{
    if(t.dataset.capitulo&&t.dataset.capitulo!==cap){cap=t.dataset.capitulo;const h=document.createElement('li');h.className='cap';h.textContent=cap;lista.appendChild(h);}
    const li=document.createElement('li'),b=document.createElement('button');b.innerHTML='<b>'+dd(i+1)+'</b>'+t.dataset.titulo;b.dataset.i=i;
    b.addEventListener('click',e=>{e.stopPropagation();sum.classList.remove('aberto');setTimeout(()=>ir(i),60);});li.appendChild(b);lista.appendChild(li);});
  $$('[data-sumario]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();sum.classList.add('aberto');}));
  $('.fechar',sum).addEventListener('click',e=>{e.stopPropagation();sum.classList.remove('aberto');});
  sum.addEventListener('click',e=>e.stopPropagation());

  /* toda imagem com data-amplia amplia */
  $$('[data-amplia]').forEach(i=>i.addEventListener('click',e=>{e.stopPropagation();$('#cxImg').src=i.dataset.amplia||i.src;$('#cxImg').alt=i.alt||'';caixa.classList.add('aberta');}));
  caixa.addEventListener('click',e=>{e.stopPropagation();caixa.classList.remove('aberta');});

  addEventListener('keydown',e=>{
    if(e.target.closest&&e.target.closest('input'))return;
    if(caixa.classList.contains('aberta')){if(e.key==='Escape')caixa.classList.remove('aberta');return;}
    if(sum.classList.contains('aberto')){if(e.key==='Escape'||e.key==='m'||e.key==='M')sum.classList.remove('aberto');return;}
    if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();ir(atual+1);}
    else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();ir(atual-1);}
    else if(e.key==='Home')ir(0);else if(e.key==='End')ir(total-1);
    else if('nN'.includes(e.key)&&e.key.length===1){verFala=!verFala;mostrarFala();}
    else if(e.key==='m'||e.key==='M')sum.classList.add('aberto');
  });
  let x0=null;addEventListener('touchstart',e=>{x0=e.touches[0].clientX;},{passive:true});
  addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>60)ir(dx<0?atual+1:atual-1);x0=null;});

  /* cursor em dois tons: ponto vermelho com halo branco e anel escuro com contorno branco */
  if(matchMedia('(pointer:fine)').matches&&!modoPdf){
    document.body.classList.add('tem-mouse');const c=$('#cursor'),a=$('#anel');let x=0,y=0,ax=0,ay=0;
    addEventListener('mousemove',e=>{document.body.classList.add('mexeu');x=e.clientX;y=e.clientY;c.style.transform='translate('+x+'px,'+y+'px)';a.classList.toggle('gr',!!e.target.closest('a,button,[data-amplia],.aba,label,input'));},{passive:true});
    (function p(){ax+=(x-ax)*.22;ay+=(y-ay)*.22;a.style.transform='translate('+ax+'px,'+ay+'px)';requestAnimationFrame(p);})();
  }
  if(!modoPdf)addEventListener('mousemove',e=>{const r=stage.getBoundingClientRect();stage.style.setProperty('--mx',((e.clientX-r.left)/r.width*100)+'%');stage.style.setProperty('--my',((e.clientY-r.top)/r.height*100)+'%');},{passive:true});

  const n0=parseInt(location.hash.slice(1),10);ir(isNaN(n0)?0:n0-1);
})();

/* ===== interações próprias das telas ===== */

/* decisões: cada cartão marca e desmarca; o selo final aparece quando as quatro estão marcadas */
document.querySelectorAll('[data-decisoes]').forEach(function(box){
  var cs=box.querySelectorAll('.dec'), selo=box.querySelector('.selo-ok');
  function conta(){var n=box.querySelectorAll('.dec.on').length; box.querySelector('[data-n]').textContent=n; if(selo)selo.classList.toggle('on',n===cs.length);}
  cs.forEach(function(c){c.addEventListener('click',function(e){e.stopPropagation();c.classList.toggle('on');conta();});});
  if(document.documentElement.classList.contains('pdf'))cs.forEach(function(c){c.classList.add('on');});
  conta();
});

/* investimento: verba anual muda e a conta de cada frente e de cada trimestre acompanha */
(function(){
  var sec=document.querySelector('[data-verba]'); if(!sec)return;
  var r=sec.querySelector('input[type=range]'), out=sec.querySelector('[data-total]');
  var fmt=function(v){return v>=1e6?'R$ '+(v/1e6).toLocaleString('pt-BR',{maximumFractionDigits:2})+' mi':'R$ '+Math.round(v/1e3).toLocaleString('pt-BR')+' mil';};
  function calc(){var tot=+r.value*1e5; out.textContent=fmt(tot);
    sec.querySelectorAll('[data-pct]').forEach(function(el){el.textContent=fmt(tot*(+el.dataset.pct)/100);});
    r.style.setProperty('--p',((r.value-r.min)/(r.max-r.min)*100)+'%');}
  ['input','change'].forEach(function(ev){r.addEventListener(ev,calc);});
  ['pointerdown','click','keydown'].forEach(function(ev){r.addEventListener(ev,function(e){e.stopPropagation();});});
  /* moedas: passar o mouse na legenda acende as moedas da frente */
  sec.querySelectorAll('[data-frente]').forEach(function(li){
    li.addEventListener('mouseenter',function(){sec.dataset.acende=li.dataset.frente;});
    li.addEventListener('mouseleave',function(){delete sec.dataset.acende;});});
  calc();
})();

/* roda do ano: a seta do centro aponta para o mês aberto */
document.querySelectorAll('.roda').forEach(function(r){
  var g=r.closest('[data-abas]'); if(!g)return; var pt=r.querySelector('.ponteiro');
  g.addEventListener('aba',function(e){if(pt)pt.style.transform='rotate('+(e.detail*30+15)+'deg)';});
});

/* explorador das 20 ocasiões: a linha do ano acende até a data aberta */
document.querySelectorAll('.oc-linha').forEach(function(l){
  var g=l.closest('[data-abas]'); var fill=l.querySelector('.oc-fill');
  g.addEventListener('aba',function(e){var b=g.querySelectorAll('.aba')[e.detail]; if(b&&fill)fill.style.width=b.style.left;});
});
