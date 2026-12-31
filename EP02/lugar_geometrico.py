#!/usr/bin/env python3
"""Think Math EP02: lugar geométrico do vértice C.

Uso: python lugar_geometrico.py [verificar|html|mp4|todos]
Dependências: SymPy (verificação), Pillow e FFmpeg (MP4).
O HTML é autocontido; não requer biblioteca externa nem servidor.
"""
from __future__ import annotations

import argparse
import math
import shutil
import subprocess
from pathlib import Path

ROOT = math.sqrt(3)
ALTURA = 1.5  # a no PDF, h no HTML original
T_MIN, T_MAX = -4.0, 4.0


def coordenadas(t, a, sinal=1, raiz=ROOT):
    """Coordenadas de C. Admite números ou símbolos SymPy."""
    if sinal not in (-1, 1):
        raise ValueError("A orientação deve ser +1 ou -1.")
    return ((t + sinal * raiz * a) / 2, (a + sinal * raiz * t) / 2)


def verificar():
    """Verificações simbólicas das equações e dos exercícios do PDF."""
    import sympy as sp

    a = sp.symbols('a', positive=True)
    t, x, t1, t2 = sp.symbols('t x t_1 t_2', real=True)
    raiz = sp.sqrt(3)
    L = a**2 + t**2
    A, B = sp.Matrix([0, a]), sp.Matrix([t, 0])
    norm2 = lambda v: sp.simplify(v.dot(v))
    total = 0

    def conferir(nome, resultado):
        nonlocal total
        if not bool(resultado):
            raise AssertionError(nome)
        total += 1
        print(f"OK {total:02d} — {nome}")

    # Equações (1)–(11): eliminação de y e fatoração equivalente.
    y_menos_a = t*x/a - L/(2*a)
    conferir("AB² = a²+t²", norm2(B-A) == L)
    conferir("Eliminação e fatoração", sp.expand(
        4*a*a*(x*x+y_menos_a**2-L) - L*((2*x-t)**2-3*a*a)) == 0)
    conferir("Fator a²+t² estritamente positivo", L.is_positive)

    C = {}
    for sinal in (1, -1):
        nome = '+' if sinal == 1 else '−'
        C[sinal] = P = sp.Matrix(coordenadas(t, a, sinal, raiz))
        p0, v = P.subs(t, 0), P.diff(t)
        conferir(f"{nome}: raiz da equação quadrática", sp.simplify((2*P[0]-t)**2-3*a*a) == 0)
        conferir(f"{nome}: substituição para y", sp.simplify(P[1]-a-y_menos_a.subs(x,P[0])) == 0)
        conferir(f"{nome}: AB² = AC²", norm2(P-A) == L)
        conferir(f"{nome}: AB² = BC²", norm2(P-B) == L)
        conferir(f"{nome}: AB·AC = (a²+t²)/2", sp.simplify((B-A).dot(P-A)-L/2) == 0)
        conferir(f"{nome}: posição = p₀ + t v", sp.simplify(P-p0-t*v) == sp.zeros(2,1))
        conferir(f"{nome}: vetor diretor unitário", norm2(v) == 1)
        conferir(f"{nome}: deslocamento", sp.simplify(P.subs(t,t2)-P.subs(t,t1)-(t2-t1)*v) == sp.zeros(2,1))
        conferir(f"{nome}: reta cartesiana", sp.simplify(P[1]-sinal*raiz*P[0]+a) == 0)
        conferir(f"{nome}: t recuperado de x", sp.simplify(2*P[0]-sinal*raiz*a-t) == 0)
        conferir(f"{nome}: interseção (0,−a)", P.subs(t,-sinal*raiz*a) == sp.Matrix([0,-a]))
        conferir(f"{nome}: comprimento da trajetória em [−a,2a]", norm2(P.subs(t,2*a)-P.subs(t,-a)) == 9*a*a)
        conferir(f"{nome}: distância de A à reta = a", sp.simplify((sinal*raiz*A[0]-A[1]-a)**2/4-a*a) == 0)
        # Tabela (a=2): as dez configurações exatas.
        for k in range(-2,3):
            q = P.subs({a:2,t:k})
            conferir(f"{nome}: tabela t={k}", norm2(q-sp.Matrix([k,0])) == 4+k*k and
                     sp.simplify(q[1]-sinal*raiz*q[0]+2) == 0)

    conferir("Reflexão no eixo y associa t a −t",
             sp.diag(-1,1)*C[1] == C[-1].subs(t,-t))
    conferir("Deslocamentos de B e C têm a mesma norma", all(
        sp.simplify(norm2(C[k].subs(t,t2)-C[k].subs(t,t1))-norm2(sp.Matrix([t2-t1,0]))) == 0
        for k in (-1,1)))
    conferir("Ângulo de 60° com o eixo x", C[1].diff(t).dot(sp.Matrix([1,0])) == sp.Rational(1,2))
    a1,a2=sp.symbols('a_1 a_2', positive=True)
    P1=sp.Matrix([0,-a1]); n=sp.Matrix([raiz,-1])
    conferir("Distância entre retas paralelas", sp.simplify((n.dot(P1)-a2)**2/norm2(n)-((a1-a2)/2)**2)==0)
    conferir("Lado 2a quando t=±√3a", all(L.subs(t,k*raiz*a)==4*a*a for k in (-1,1)))
    conferir("Comprimento mínimo no parâmetro zero", L.subs(t,0)==a*a and sp.simplify(L-a*a)==t*t)
    print(f"PASS — {total} verificações simbólicas.")


# HTML original recuperado do episódio: desenho e controles incorporados.
# Mantém a notação h para a altura fixa, equivalente ao a da nota.
HTML = r'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Think Math — Lugar geométrico do vértice C</title>
<style>
:root{--paper:#f7f3e9;--ink:#1c2932;--muted:#666761;--blue:#355d77;--red:#a34c3b;--gold:#a8894e;--rule:#c9c1b1}
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#10191f;color:var(--ink)}body{font-family:Georgia,'Times New Roman',serif}
#shell{position:absolute;inset:0 0 76px;display:grid;place-items:center;overflow:hidden}#stage{width:1600px;height:900px;flex-shrink:0;transform-origin:center;position:absolute;padding:46px 72px 38px;display:flex;flex-direction:column;background:var(--paper);box-shadow:0 0 65px #0005;overflow:hidden}
#stage:before{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 45% 35%,#ffffff42,transparent 68%),linear-gradient(120deg,#ad97600d,transparent 45%,#ad976009)}
header,footer{position:relative;display:flex;justify-content:space-between;align-items:center;color:var(--muted)}header{height:43px;border-bottom:1px solid var(--rule);font-size:20px;letter-spacing:1px;font-variant:small-caps}footer{height:34px;border-top:1px solid var(--rule);font-size:17px}
h1{position:relative;margin:24px 0 7px;font-size:52px;line-height:1.08;font-weight:400;letter-spacing:-1px}p{margin:0}.subtitle{font-size:25px;color:var(--muted);position:relative}
.content{position:relative;flex:1;min-height:0;display:grid;grid-template-columns:970px 1fr;gap:34px;align-items:center;margin:15px 0 15px}
.visual{width:970px;height:612px}canvas{width:100%;height:100%;display:block}
.notes{border-left:1px solid var(--rule);padding-left:34px;align-self:stretch;display:flex;flex-direction:column;justify-content:center;gap:15px}
.label{font:18px Georgia,serif;letter-spacing:1px;font-variant:small-caps;color:var(--muted)}.eq{font-family:'Cambria Math','Times New Roman',serif;font-size:35px;line-height:1.3;white-space:nowrap}.blue{color:var(--blue)}.red{color:var(--red)}.result{font-size:43px}.divider{border-top:1px solid var(--rule);padding-top:20px;margin-top:5px}.value{font-variant-numeric:tabular-nums;font-size:28px}.fraction{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.04;font-size:.87em;padding:0 2px}.fraction span:first-child{border-bottom:1px solid currentColor;padding:0 4px 3px}.fraction span:last-child{padding-top:2px}.hint{font-size:21px;color:var(--muted);line-height:1.35}
#toolbar{position:absolute;bottom:0;left:0;right:0;min-height:76px;display:flex;align-items:center;justify-content:center;gap:10px;padding:10px 15px;background:#18242d;border-top:1px solid #50606a;color:#eee9df;font:15px Arial,sans-serif;flex-wrap:wrap;z-index:5}
button,select{font:inherit;color:#f7f3e9;background:#263945;border:1px solid #66727b;border-radius:5px;padding:10px 14px;cursor:pointer}button:hover,select:hover{background:#3a4d59}button:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid #dfc286;outline-offset:3px}button.primary{background:#f0e4c9;color:#1c2932;border-color:#e0cc9b;font-weight:600;min-width:112px}button.primary:hover{background:#fff4dc}.control{display:flex;align-items:center;gap:9px;white-space:nowrap}#scrub{width:clamp(110px,22vw,310px);accent-color:#dfc286;cursor:pointer}#tRead{min-width:67px;font-variant-numeric:tabular-nums}.vsep{height:28px;width:1px;background:#52606a;margin:0 3px}
body.clean #toolbar,body.expanded #toolbar{display:none}body.clean #shell,body.expanded #shell{bottom:0}body.clean{cursor:none}#exitView{display:none;position:absolute;bottom:12px;right:12px;z-index:6;font:14px Arial,sans-serif;opacity:.06}body.clean #exitView,body.expanded #exitView{display:block}#exitView:hover,#exitView:focus-visible{opacity:1;cursor:pointer}@media(pointer:coarse){#exitView{opacity:1}}
#status{position:absolute;z-index:8;bottom:90px;left:50%;transform:translateX(-50%);color:#f7f3e9;background:#18242d;border:1px solid #66727b;padding:10px 15px;border-radius:5px;font:14px Arial,sans-serif;max-width:90vw;text-align:center}body.clean #status,body.expanded #status{bottom:50px}#help{position:absolute;bottom:90px;right:15px;z-index:7;background:#18242d;color:#f7f3e9;font:16px/1.6 Arial,sans-serif;border:1px solid #66727b;border-radius:7px;padding:18px;width:min(380px,95vw);box-shadow:0 10px 40px #0004}#help h2{font:24px Georgia;margin:0 0 10px}#help button{float:right;padding:4px 9px}#help dl{display:grid;grid-template-columns:105px 1fr;margin:0;gap:6px}#help dt{color:#dfc286}#help dd{margin:0}[hidden]{display:none!important}
@media(max-width:850px){#toolbar{gap:6px;padding:8px;min-height:100px;font-size:13px}#toolbar button,#toolbar select{padding:8px 9px}#shell{bottom:100px}.vsep{display:none}#help,#status{bottom:110px}}
</style>
</head>
<body>
<div id="shell"><main id="stage" aria-label="Demonstração interativa do lugar geométrico">
<header><span>Think Math</span><span>Geometria analítica</span></header>
<h1>Lugar geométrico do vértice C</h1>
<p class="subtitle">Um vértice fixo, um vértice móvel e um triângulo equilátero de orientação positiva.</p>
<div class="content">
<div class="visual"><canvas id="diagram" width="1940" height="1224" aria-label="Triângulo equilátero ABC com B no eixo x e C descrevendo uma reta inclinada de sessenta graus"></canvas></div>
<aside class="notes">
<div class="label">Sistema de referência</div>
<div class="eq">A = (0, <i>h</i>)</div>
<div class="eq blue">B = (<i>t</i>, 0)</div>
<div class="eq red"><i>x</i> = <span class="fraction"><span><i>t</i></span><span>2</span></span> + <span class="fraction"><span>√3</span><span>2</span></span><i>h</i></div>
<div class="eq red"><i>y</i> = <span class="fraction"><span>√3</span><span>2</span></span><i>t</i> + <span class="fraction"><span><i>h</i></span><span>2</span></span></div>
<div class="divider label">Lugar geométrico</div>
<div class="eq result red"><i>y</i> = √3<i>x</i> − <i>h</i></div>
<div class="eq">θ = 60°</div>
<div class="divider value blue" id="paramText">t = −4,00</div>
<div class="hint">h = 1,5 (constante)</div>
<div class="hint red" id="coordsText">C = (−0,70; −2,71)</div>
</aside>
</div>
<footer><span>Osvaldo L. Santos-Pereira, PhD</span><span>O movimento de C tem direção constante.</span></footer>
</main></div>
<div id="toolbar" role="toolbar" aria-label="Controles da animação">
<button class="primary" id="play" aria-label="Reproduzir" title="Espaço">▶ Reproduzir</button>
<button id="reset" title="R">↺ Reiniciar</button>
<span class="vsep"></span>
<label class="control">Velocidade <select id="speed"><option value=".25">0,25×</option><option value=".5">0,5×</option><option selected value="1">1×</option><option value="2">2×</option><option value="4">4×</option></select></label>
<label class="control"><span>t</span><input type="range" id="scrub" min="-4" max="4" step=".01" value="-4" aria-label="Parâmetro t"></label><output id="tRead" for="scrub">−4,00</output>
<span class="vsep"></span>
<button id="fullscreen" aria-pressed="false" title="F">Tela cheia</button>
<button id="clean" aria-pressed="false" title="H">Ocultar controles</button>
<button id="helpBtn" aria-label="Atalhos" title="?">?</button>
</div>
<button id="exitView">Mostrar controles</button>
<div hidden id="status" role="status" aria-live="polite"></div>
<section hidden id="help" aria-label="Atalhos"><button id="closeHelp" aria-label="Fechar ajuda">×</button><h2>Atalhos</h2><dl><dt>Espaço</dt><dd>Reproduzir / pausar</dd><dt>← / →</dt><dd>Alterar t</dd><dt>R</dt><dd>Reiniciar</dd><dt>F</dt><dd>Tela cheia</dd><dt>H</dt><dd>Ocultar / mostrar controles</dd><dt>Esc</dt><dd>Restaurar controles / fechar ajuda</dd><dt>?</dt><dd>Ajuda</dd></dl></section>
<script>
'use strict';
const $=id=>document.getElementById(id);
const h=1.5,root=Math.sqrt(3),lo=-4,hi=4;
const state={t:lo,playing:false,speed:1,clean:false,expanded:false,last:null};
const colors={ink:'#1c2932',muted:'#666761',blue:'#355d77',red:'#a34c3b',rule:'#c9c1b1',paper:'#f7f3e9'};
const ctx=$('diagram').getContext('2d'), W=970,H=612, scale=67, ox=465,oy=317;
const pt=(x,y)=>[ox+scale*x,oy-scale*y];
const coords=t=>[(t+root*h)/2,(root*t+h)/2];
const fmt=x=>Math.abs(x)<.0005?'0,00':x.toFixed(2).replace('.',',').replace('-','−');
function line(a,b,color,width=1,dash=[]){ctx.beginPath();ctx.setLineDash(dash);ctx.moveTo(...a);ctx.lineTo(...b);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();ctx.setLineDash([])}
function dot(p,color){ctx.beginPath();ctx.arc(...p,6.5,0,2*Math.PI);ctx.fillStyle=color;ctx.fill();ctx.strokeStyle=colors.paper;ctx.lineWidth=1.8;ctx.stroke()}
function label(text,x,y,color=colors.ink,size=23,align='left',bg=false){ctx.font=size+'px Georgia';ctx.textAlign=align;ctx.textBaseline='middle';if(bg){const w=ctx.measureText(text).width;const l=align==='center'?x-w/2:align==='right'?x-w:x;ctx.fillStyle=colors.paper;ctx.fillRect(l-4,y-size*.65,w+8,size*1.3)}ctx.fillStyle=color;ctx.fillText(text,x,y)}
function arrow(a,b,color){line(a,b,color,1.6);let angle=Math.atan2(b[1]-a[1],b[0]-a[0]);for(const q of [-.52,.52])line(b,[b[0]-11*Math.cos(angle+q),b[1]-11*Math.sin(angle+q)],color,1.6)}
function draw(){
 ctx.setTransform(2,0,0,2,0,0);ctx.clearRect(0,0,W,H);
 const xMin=-5.4,xMax=5.4,yMin=-3.8,yMax=4.6;
 // equal scale along the two axes
 for(let x=-5;x<=5;x++){line(pt(x,yMin),pt(x,yMax),'#ded8ca',.8);if(x!==0)label(String(x),pt(x,0)[0],oy+16,'#817d72',15,'center')}
 for(let y=-3;y<=4;y++){line(pt(xMin,y),pt(xMax,y),'#ded8ca',.8);if(y!==0)label(String(y),ox-12,pt(0,y)[1],'#817d72',15,'right')}
 arrow(pt(xMin,0),pt(xMax,0),colors.blue);arrow(pt(0,yMin),pt(0,yMax),colors.muted);
 label('R',pt(5.1,0)[0],oy-20,colors.blue,25,'right');
 label('x',pt(5.4,0)[0]+14,oy+16,colors.blue,22);
 label('y',ox+13,pt(0,yMax)[1]+8,colors.muted,22);
 label('O',ox-13,oy+18,colors.muted,18,'right');
 const minX=(yMin+h)/root,maxX=(yMax+h)/root;
 line(pt(minX,yMin),pt(maxX,yMax),'#ba7968',2,[7,6]);
 label('R′',pt(2.45,4.32)[0],pt(2.45,4.32)[1],colors.red,26,'right');
 const A=pt(0,h),B=pt(state.t,0),C=pt(...coords(state.t));
 ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...B);ctx.lineTo(...C);ctx.closePath();ctx.fillStyle='#355d771c';ctx.fill();
 line(pt(lo,0),B,'#355d7780',3.8);line(pt(...coords(lo)),C,colors.red,3.8);
 for(const [a,b] of [[A,B],[B,C],[C,A]])line(a,b,colors.ink,2.2);
 const I=pt(h/root,0);ctx.beginPath();ctx.arc(...I,30,-Math.PI/3,0);ctx.strokeStyle=colors.red;ctx.lineWidth=1.5;ctx.stroke();
 label('60°',I[0]+40,I[1]-15,colors.red,19,'left',true);
 dot(A,colors.ink);dot(B,colors.blue);dot(C,colors.red);
 label('A = (0,h)',A[0]-13,A[1]-15,colors.ink,23,'right',true);
 label('B = (t,0)',B[0],B[1]+34,colors.blue,23,'center',true);
 // place C label relative to point; upper/lower positions use additional clearance
 const nearTop=C[1]<70, nearAxis=Math.abs(C[1]-oy)<26;
 label('C = (x,y)',C[0]+14,C[1]+(nearTop?19:nearAxis?-27:-12),colors.red,23,'left',true);
}
function render(){state.t=Math.max(lo,Math.min(hi,state.t));$('scrub').value=state.t;$('tRead').textContent=fmt(state.t);$('paramText').textContent='t = '+fmt(state.t);const [x,y]=coords(state.t);$('coordsText').textContent='C = ('+fmt(x)+'; '+fmt(y)+')';$('play').textContent=state.playing?'❚❚ Pausar':'▶ Reproduzir';$('play').setAttribute('aria-label',state.playing?'Pausar':'Reproduzir');draw()}
function pause(){state.playing=false;state.last=null}
function togglePlay(){if(state.playing){pause()}else{if(state.t>=hi)state.t=lo;state.playing=true;state.last=null}render()}
function reset(){pause();state.t=lo;render()}
$('play').onclick=togglePlay;$('reset').onclick=reset;
$('speed').onchange=e=>{state.speed=Number(e.target.value)};
$('scrub').oninput=e=>{pause();state.t=Number(e.target.value);render()};
function tick(now){if(state.playing){if(state.last!==null){state.t+=Math.min((now-state.last)/1000,.1)*.8*state.speed;if(state.t>=hi){state.t=hi;pause()}}if(state.playing)state.last=now;render()}requestAnimationFrame(tick)}
document.addEventListener('visibilitychange',()=>state.last=null);
function fit(){const r=$('shell').getBoundingClientRect();$('stage').style.transform='scale('+Math.min(r.width/1600,r.height/900)+')'}
window.addEventListener('resize',fit);new ResizeObserver(fit).observe($('shell'));
function applyView(){document.body.classList.toggle('clean',state.clean);document.body.classList.toggle('expanded',state.expanded);$('clean').setAttribute('aria-pressed',String(state.clean));$('exitView').textContent=state.expanded?'Sair do modo expandido':'Mostrar controles';fit()}
function toggleClean(){state.clean=!state.clean;applyView()}
let statusTimer;
function message(s){clearTimeout(statusTimer);$('status').textContent=s;$('status').hidden=false;statusTimer=setTimeout(()=>$('status').hidden=true,2500)}
function syncFullscreen(){let actual=!!document.fullscreenElement;$('fullscreen').setAttribute('aria-pressed',String(actual));$('fullscreen').textContent=actual?'Sair da tela cheia':'Tela cheia';if(actual){state.expanded=false;applyView()}fit()}
document.addEventListener('fullscreenchange',syncFullscreen);
async function fullscreen(){if(state.expanded){state.expanded=false;applyView();return}if(document.fullscreenElement){try{await document.exitFullscreen()}catch(e){message('Não foi possível sair da tela cheia. Use Esc.')}return}try{if(!document.documentElement.requestFullscreen)throw Error('indisponível');await document.documentElement.requestFullscreen();if(!document.fullscreenElement)throw Error('não ativado');syncFullscreen()}catch(e){state.expanded=true;applyView();message('Tela cheia indisponível. Modo expandido ativado.')} }
$('fullscreen').onclick=fullscreen;$('clean').onclick=toggleClean;$('exitView').onclick=()=>{state.clean=false;state.expanded=false;applyView()};
$('helpBtn').onclick=()=>$('help').hidden=!$('help').hidden;$('closeHelp').onclick=()=>$('help').hidden=true;
document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(!$('help').hidden){$('help').hidden=true;return}if(state.clean||state.expanded){state.clean=false;state.expanded=false;applyView()}return}if(/^(INPUT|SELECT|BUTTON|TEXTAREA)$/.test(document.activeElement.tagName)&&[' ','ArrowLeft','ArrowRight','Enter'].includes(e.key))return;switch(e.key.toLowerCase()){case ' ':e.preventDefault();togglePlay();break;case 'r':reset();break;case 'f':fullscreen();break;case 'h':toggleClean();break;case '?':$('help').hidden=!$('help').hidden;break;case 'arrowleft':case 'arrowright':e.preventDefault();pause();state.t+=(e.key==='ArrowLeft'?-.1:.1);render();break}});
fit();render();requestAnimationFrame(tick);
</script>
</body></html>
'''


def gerar_html(destino: Path):
    """Recria o HTML original, sem assets externos."""
    destino.write_text(HTML, encoding="utf-8")
    print(f"HTML: {destino}")


def gerar_mp4(destino: Path, fps=24, duracao=12):
    """Animação Full HD, sem áudio, t de −4 a +4; orientação positiva."""
    from PIL import Image, ImageDraw, ImageFont

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise RuntimeError("Instale o FFmpeg para gerar o MP4.")
    W,H = 1920,1080
    fator = 1.5
    papel, tinta, azul, vermelho, cinza, grade = (
        '#f7f3e9','#1c2932','#355d77','#a34c3b','#666761','#dcd5c7')
    fonts = {}
    def fonte(tam, serif=False, bold=False):
        key=(tam,serif,bold)
        if key not in fonts:
            family='DejaVuSerif' if serif else 'DejaVuSans'
            name=family+('-Bold' if bold else '')+'.ttf'
            fonts[key]=ImageFont.truetype(name,round(tam*fator))
        return fonts[key]

    def xy(p): return tuple(round(i*fator) for i in p)
    def pt(x,y): return (382+55*x,397-55*y)
    def linha(d, pts, cor, esp=1.5):
        d.line([xy(p) for p in pts],fill=cor,width=max(1,round(esp*fator)),joint='curve')
    def txt(d,p,s,tam,cor=tinta,anchor='la',serif=False,bold=False):
        d.text(xy(p),s,font=fonte(tam,serif,bold),fill=cor,anchor=anchor)
    def ponto(d,p,cor):
        x,y=p; r=5.5
        d.ellipse([xy((x-r,y-r)),xy((x+r,y+r))],fill=cor,outline=papel,width=2)
    def seta(d,p,q,cor):
        linha(d,[p,q],cor,1.5)
        ang=math.atan2(q[1]-p[1],q[0]-p[0])
        for delta in (-.53,.53):
            linha(d,[q,(q[0]-9*math.cos(ang+delta),q[1]-9*math.sin(ang+delta))],cor,1.5)
    def tracejado(d,p,q,cor,esp=1.6):
        dx,dy=q[0]-p[0],q[1]-p[1]; n=math.hypot(dx,dy)
        for k in range(0,int(n),12):
            linha(d,[(p[0]+dx*k/n,p[1]+dy*k/n),(p[0]+dx*min(k+6,n)/n,p[1]+dy*min(k+6,n)/n)],cor,esp)

    base=Image.new('RGB',(W,H),papel)
    d=ImageDraw.Draw(base)
    txt(d,(48,25),'THINK MATH  /  EP 02',17,azul,bold=True)
    txt(d,(1232,25),'GEOMETRIA ANALÍTICA',17,cinza,anchor='ra')
    linha(d,[(48,52),(1232,52)],grade)
    txt(d,(48,71),'Lugar geométrico do vértice C',34,serif=True)
    txt(d,(48,119),'A fixo; B percorre a reta r; C permanece na orientação positiva.',19,cinza)
    for k in range(-5,6):
        linha(d,[pt(k,-3.65),pt(k,4.35)],grade,.8)
        if k: txt(d,(pt(k,0)[0],412),str(k),12,cinza,anchor='ma')
    for k in range(-3,5):
        linha(d,[pt(-5.15,k),pt(5.15,k)],grade,.8)
        if k: txt(d,(370,pt(0,k)[1]),str(k),12,cinza,anchor='rm')
    seta(d,pt(-5.15,0),pt(5.25,0),azul)
    seta(d,pt(0,-3.65),pt(0,4.4),cinza)
    txt(d,(pt(5.25,0)[0]+12,408),'x',18,azul)
    txt(d,(395,pt(0,4.4)[1]-5),'y',18,cinza)
    txt(d,(369,414),'O',15,cinza,anchor='ra')
    txt(d,(650,374),'r',21,azul,serif=True)
    p=pt((-3.65+ALTURA)/ROOT,-3.65);q=pt((4.35+ALTURA)/ROOT,4.35)
    tracejado(d,p,q,vermelho)
    txt(d,(q[0]+6,q[1]+10),'s',21,vermelho,serif=True)
    linha(d,[(742,165),(742,622)],grade)
    txt(d,(780,175),'SISTEMA DE REFERÊNCIA',16,cinza,bold=True)
    txt(d,(780,210),'A = (0, a)',24,serif=True)
    txt(d,(780,252),'B = (t, 0)',24,azul,serif=True)
    txt(d,(780,294),'x = (t + √3 a)/2',24,vermelho,serif=True)
    txt(d,(780,336),'y = (a + √3 t)/2',24,vermelho,serif=True)
    linha(d,[(780,385),(1232,385)],grade)
    txt(d,(780,402),'LUGAR GEOMÉTRICO',16,cinza,bold=True)
    txt(d,(780,435),'y = √3 x − a',33,vermelho,serif=True)
    txt(d,(780,487),'θ = 60°',23,serif=True)
    txt(d,(780,531),'a = 1,5 (constante)',18,cinza)
    linha(d,[(48,657),(1232,657)],grade)
    txt(d,(48,674),'Osvaldo L. Santos-Pereira',15,cinza)
    txt(d,(1232,674),'O deslocamento de C tem direção constante.',15,cinza,anchor='ra')

    def fmt(x): return f'{x:.2f}'.replace('.',',').replace('-','−')
    nframes=round(fps*duracao)
    hold=.75
    if duracao<=2*hold:
        raise ValueError("Duração deve ser maior que 1,5 s.")
    cmd=[ffmpeg,'-y','-hide_banner','-loglevel','error','-f','rawvideo','-pixel_format','rgb24',
         '-video_size',f'{W}x{H}','-framerate',str(fps),'-i','-','-an','-c:v','libx264',
         '-preset','fast','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart',str(destino)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for i in range(nframes):
            frac=min(1,max(0,(i/fps-hold)/(duracao-2*hold)))
            t=T_MIN+(T_MAX-T_MIN)*frac
            x,y=coordenadas(t,ALTURA)
            frame=base.copy()
            painter=ImageDraw.Draw(frame)
            A,B,C=pt(0,ALTURA),pt(t,0),pt(x,y)
            overlay=Image.new('RGBA',(W,H),(0,0,0,0))
            ImageDraw.Draw(overlay).polygon([xy(A),xy(B),xy(C)],fill=(53,93,119,33))
            frame=Image.alpha_composite(frame.convert('RGBA'),overlay).convert('RGB')
            painter=ImageDraw.Draw(frame)
            linha(painter,[pt(T_MIN,0),B],azul,3)
            linha(painter,[pt(*coordenadas(T_MIN,ALTURA)),C],vermelho,3)
            linha(painter,[A,B,C,A],tinta,2.2)
            for p,c in ((A,tinta),(B,azul),(C,vermelho)): ponto(painter,p,c)
            # O rótulo do vértice móvel acompanha C; o caso t=0 não encobre A.
            txt(painter,(A[0]-10,A[1]-14),'A',20,tinta,anchor='rm',serif=True,bold=True)
            txt(painter,(B[0],B[1]+30),'B',20,azul,anchor='ma',serif=True,bold=True)
            txt(painter,(C[0]+11,C[1]+(13 if C[1]<176 else -14)),'C',20,vermelho,anchor='lm',serif=True,bold=True)
            txt(painter,(780,568),'t = '+fmt(t),23,azul,bold=True)
            txt(painter,(780,604),'C = ('+fmt(x)+'; '+fmt(y)+')',19,vermelho)
            proc.stdin.write(frame.tobytes())
    except Exception:
        proc.kill()
        raise
    finally:
        proc.stdin.close()
        code=proc.wait()
    if code:
        raise RuntimeError(f"FFmpeg retornou código {code}.")
    print(f"MP4: {destino} ({duracao} s; {W}×{H}; {fps} fps)")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('acao',nargs='?',choices=('verificar','html','mp4','todos'),default='todos')
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    if args.acao in ('verificar','todos'): verificar()
    if args.acao in ('html','todos'): gerar_html(args.output/'lugar_geometrico.html')
    if args.acao in ('mp4','todos'): gerar_mp4(args.output/'lugar_geometrico.mp4')


if __name__=='__main__':
    main()
